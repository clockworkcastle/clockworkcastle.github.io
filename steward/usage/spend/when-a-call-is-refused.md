---
title: 'When A Call Is Refused'
permalink: /steward/usage/spend/when-a-call-is-refused/
nav_order: 4
parent: 'Spend'
grand_parent: 'Usage'
---

# When A Call Is Refused

{% raw %}
When the allowance can't take a call at its priority, it throws `Steward.Refused` (an `IllegalStateException`)
where your code made the call, before anything is sent. Its message says why, and `retryAfter()` when it could go:
the reset, the API's `Retry-After`, or the next free slot.

```
1 call needed, 0 remaining (50 kept spare) until it resets
```

## In A Web Request

Nothing to write: Steward responds with `503 Service Unavailable`, with the reason as a Problem Detail (RFC 9457) and a
`Retry-After`, so the page can show it.

```
HTTP/1.1 503 Service Unavailable
Retry-After: 3600
Content-Type: application/problem+json

{"type": "about:blank", "title": "Service Unavailable", "status": 503, "detail": "1 call needed, 0 remaining (50 kept spare) until it resets"}
```

To respond differently, your own handler wins:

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

## In A Scheduled Job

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

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

## With Endpoints

Often there's nothing to catch. A [read](/steward/usage/fetch/reading/) that's due but can't be afforded uses what's saved, up to
`stale-if-low` old, and only throws when there's nothing recent enough; a plan's `run()` doesn't throw at all, it
says why it stopped:

```java
StewardEndpoints.Read<List<Fixture>> r = endpoints.call(ScoresApi::fixtures, "PL").readWithInfo(() -> fixtures.findByLeague("PL"));
r.stale();          // true: the allowance was low, so this is the saved copy

Steward.Ran<Integer> ran = steward.plan().add(endpoints.calls(ScoresApi::squad)).run();
ran.stopped();      // "Stopped: 1 call needed, 0 remaining until it resets", or null
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/spend/pooled-allowances/">&larr; Pooled Allowances</a>
<a href="/steward/usage/plan/">Plan &rarr;</a>
</nav>
