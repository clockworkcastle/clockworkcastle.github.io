---
title: 'Exception Handling'
permalink: /steward/spending/exception-handling/
nav_order: 4
parent: 'Spending'
grand_parent: 'Steward'
---

# Exception Handling

{% raw %}
Steward throws in two places: when a call can't go (while running), and when something is set up wrong (at start-up).

### A Refused Call

When the allowance can't take a call at its priority, it throws `Steward.Refused` (an `IllegalStateException`)
where your code made the call, before anything is sent. Its message says why, and `retryAfter()` when it could go:
the reset, the API's `Retry-After`, or the next free slot.

```
1 call needed, 0 remaining (50 kept spare) until it resets
```

#### In A Web Request

Nothing to write: Steward answers `503 Service Unavailable`, with the reason as a Problem Detail (RFC 9457) and a
`Retry-After`, so the page can show it.

```
HTTP/1.1 503 Service Unavailable
Retry-After: 3600
Content-Type: application/problem+json

{"type": "about:blank", "title": "Service Unavailable", "status": 503, "detail": "1 call needed, 0 remaining (50 kept spare) until it resets"}
```

To answer differently, your own handler wins:

```java
@RestControllerAdvice
class ApiLimits {

    @ExceptionHandler(Steward.Refused.class)
    ResponseEntity<String> refused(Steward.Refused e) {
        return ResponseEntity.status(HttpStatus.TOO_MANY_REQUESTS)
                .header(HttpHeaders.RETRY_AFTER, String.valueOf(e.retryAfter().toSeconds()))
                .body("Out of calls for today: " + e.getMessage());
    }
}
```

#### In A Scheduled Job

Catch it, and try again once it could go:

```java
@Scheduled(fixedRate = 30, timeUnit = TimeUnit.MINUTES)
void refresh() {
    try {
        scores.fixtures("PL");
    } catch (Steward.Refused low) {
        log.info("Skipping this refresh: {}", low.getMessage());          // the next run tries again
    }
}
```

#### With Endpoints

Often there's nothing to catch. A [read](/steward/fetching/reading/) that's due but can't be afforded uses what's saved, up to
`stale-if-low` old, and only throws when there's nothing recent enough; a plan's `run()` doesn't throw at all, it
says why it stopped:

```java
Endpoints.Read<List<Fixture>> r = endpoints.readWithInfo(ScoresApi::fixtures, "PL", () -> fixtures.findByLeague("PL"));
r.stale();          // true: the allowance was low, so this is the saved copy

Steward.Ran<Integer> ran = steward.plan().add(endpoints.calls(ScoresApi::squad)).run();
ran.stopped();      // "Stopped: 1 call needed, 0 remaining until it resets", or null
```

### At Start-Up

A mistake in how Steward is set up stops the app as it starts, naming what's wrong, so it's never found later:

| Mistake | Message |
|---|---|
| two allowances with one name | "Two allowances are named scores-api" |
| an allowance with no limit or period | "steward.allowances.scores-api needs a limit and a period (day or month)" |
| a `@StaleAfter`{:.language-java .highlight} that isn't a duration | "ScoresApi.fixtures: @StaleAfter is a duration (6h, 30m, 1d) or forever, not often" |
| a `stale-after` that isn't a duration | "steward.allowances.scores-api.fetch /fixtures/**: stale-after is a duration (6h, 30m, 1d) or forever, not often" |
| an endpoint expression naming a missing method | "ScoresApi.fixtures: @ForEach values: no method leages() on bean settings" |
| `@ForEach after`{:.language-java .highlight} naming no method | "ScoresApi.squad: @ForEach after names no method of ScoresApi: fixturs" |
| two endpoint methods with one name and number of parameters | "ScoresApi.odds: two methods with 2 parameters; Steward needs each endpoint to be one method (rename one)" |

Asking about an allowance that isn't declared, such as `steward.balance("scores-ap")`, throws an
`IllegalArgumentException`: "No allowance declared for scores-ap".
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/spending/pooled-allowances/">&larr; Pooled Allowances</a>
<a href="/steward/planning/">Planning &rarr;</a>
</nav>
