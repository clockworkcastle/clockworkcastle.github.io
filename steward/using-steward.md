---
title: 'Using Steward'
permalink: /steward/using-steward/
nav_order: 4
parent: 'Steward'
---

# Using Steward

{% raw %}
One section per job your app does with Steward. The numbers are the football app part way through a day: 952 of
its 1,000 calls left, 50 of them kept spare.

### Keep calls for important work

Some calls matter more than others: the live score of the match someone is watching matters more than a backfill of
last season's results. Run work at a priority, and when calls run low the less important work stops first.

```java
Steward.at(Priority.ESSENTIAL, () -> liveScore(matchId));    // GET /matches/{id}/live: may spend the 50 kept spare
Steward.at(Priority.OPTIONAL, () -> loadLastSeason("PL"));   // GET /results pages: stops once 30% is left
```

Every call made inside `Steward.at(...)`, however deep in your code, is checked at that priority. Calls outside it
are `NORMAL`.

| Priority | Goes while | In the example |
|---|---|---|
| `ESSENTIAL` | anything's left, the reserve too | the live score of the match being watched |
| `NORMAL` (default) | more than the reserve is left | this week's fixtures |
| `OPTIONAL` | more than 30% is left | last season's results, as a one-off backfill |

With 1,000 a day, 50 kept spare and optional work stopping at 30%, each priority may spend down to its own line:

```mermaid
flowchart LR
    A["1,000 left"] -->|optional work stops at 300| B["300 left"]
    B -->|normal work stops at 50| C["50 left: the reserve"]
    C -->|only essential work| D["0 left"]
```

At 0 Steward stops, even for essential work: it doesn't send calls and wait for the API to refuse them, because some
APIs don't refuse past their free amount; they bill for it. Google Maps Platform, for one, charges per thousand
requests beyond each kind of request's free monthly amount. The reserve and the 30% are set per allowance
(`reserve()`, `optionalFloor()`: [Configuration](/steward/configuration/)).

### Show what's left

For a settings page, a status bar or a usage box: what's been spent, what's left and when it starts again.

```java
Steward.Now now = steward.now("scores-api");
now.left();        // 952
now.spent();       // 48
now.available();   // 902: left less the reserve
now.resetsAt();    // 2026-12-05T00:00:00Z
now.fromApi();     // true: "left" is the API's own count, not Steward's
now.warnings();    // anything that doesn't add up (Warnings)

steward.all();     // every allowance, in the order declared
```

These are plain reads: they never call the API. What each warning means is in [Warnings](/steward/warnings/).

### Name what your app does

Most work is more than one call: a refresh across five competitions, following a match for two hours. Name each
kind once, with what it costs per unit, and Steward can price it, check it and learn what it really costs. You choose
the unit: a competition, a page, a refresh.

```java
static final Action FIXTURES    = Action.of("scores-api", "fixtures", Cost.each(1));    // 1 per competition
static final Action LAST_SEASON = Action.of("scores-api", "last season", Cost.each(1))  // 1 per page of results
        .ranged().at(Priority.OPTIONAL);                                               // up to that many
static final Action LIVE_MATCH  = Action.of("scores-api", "live match", Cost.each(2))   // 2 per refresh: /live, /stats
        .stepByStep();
```

| | |
|---|---|
| `Cost.fixed(2)`, `Cost.each(1)`, `Cost.each(1).plus(2)` | 2 calls; 1 per unit; 2 plus 1 per unit |
| `.ranged()` | the units are the most: "up to 40 calls" |
| all-or-nothing (default) | refused before it starts unless its most fits |
| `.stepByStep()` | each call checked; stops when the next won't fit |
| `.at(priority)` | the priority it runs at (default `NORMAL`) |

### Show the cost before spending

Before a button or a job spends calls, show what it will cost and what's left.

```java
int refreshes = 120 / 2;               // a 2-hour match, one refresh every 2 minutes: 60 refreshes (2 calls each)
String settings = "refresh 120 s";     // what the cost depends on: refreshing every 60 s would cost more

steward.estimate(FIXTURES, 5, null).text();                   // "5 calls · 902 left"
steward.estimate(LAST_SEASON, 40, null).text();               // "up to 40 calls · 652 left" (optional: above 30%)
steward.estimate(LIVE_MATCH, refreshes, settings).text();     // "about 132 calls · 902 left"
```

You pass how many units (here 60 refreshes, spread over the match, not 60 calls at once) and a **settings label**:
any text naming the settings the cost depends on, or `null`. "Up to" is a ranged action at its most; "about" is a
learnt cost ([Learn what work really costs](/steward/using-steward/#learn-what-work-really-costs)). One that doesn't fit reads
"1000 calls needed, 902 left until it resets", and `estimate(...).fits()` is `false`.

For a single cost with no action: `steward.estimate("scores-api", 12).text()` gives "12 calls · 902 left".

### Ask before spending

When a person starts the work (a button, a page), ask them first when it costs a lot, and offer something smaller
when it won't fit. Steward says whether to ask, why, and the choices; showing them is your app's job.

```java
Offer offer = steward.offer(LIVE_MATCH, refreshes, settings);
offer.ask();       // true
offer.why();       // "about 132 calls is 15% of the 902 left"
offer.choices();   // "about 132 calls · 902 left"
                   // "Not now: starts again at 00:00 UTC"
```

It asks when the work doesn't fit, when it would cross a priority's line (spend the reserve, or take what's left
below where optional work stops), or when it costs more than 10% of what's left (`askAbove()`; 0 asks every time).
Small work isn't asked about: `ask()` is false, and the one choice is all of it.

| Choice | Offered when | Example |
|---|---|---|
| `ALL` | it fits | "about 132 calls · 902 left" |
| `WHAT_FITS` | an "up to" or step-by-step action doesn't fit whole | "20 of the 40 · 20 calls" |
| `IMPORTANT_ONLY` | a plan doesn't fit, but does without its optional work (`plan.offer()`) | "Only the important parts: 137 calls" |
| `NOT_NOW` | always | "Not now: starts again at 00:00 UTC" |

Each choice has its `units()` (or a plan's `items()`) to run. An offer holds nothing: whatever the person picks is
checked again when it runs, so if other work spent the calls meanwhile, the run is refused with its reason.

In a web app, that's two requests: one for the offer, one to run the choice.

```java
@GetMapping("/api/matches/{id}/follow/offer")       // the pop-up: why, and the choices
Offer offer(@PathVariable long id) {
    return steward.offer(LIVE_MATCH, refreshes, settings);
}

@PostMapping("/api/matches/{id}/follow")            // the person chose: run it
Match follow(@PathVariable long id, @RequestParam long units) {
    return steward.run(LIVE_MATCH, units, settings, () -> followMatch(id, units)).result();
}
```

### Know how many more fit

For a line like "you can watch about 6 more matches today".

```java
steward.room(LIVE_MATCH, refreshes, settings).text();         // "about 6 more (132 calls each, 902 left)"
steward.room(LIVE_MATCH, refreshes, settings).times();        // 6
```

It divides what's left at the action's priority by what one run costs: the learnt cost once there is one.

### Run it

Run the work through Steward so every call inside counts towards it, and its real cost is learnt.

```java
Steward.Ran<Match> ran = steward.run(LIVE_MATCH, refreshes, settings, () -> followMatch(id));
ran.spent();     // 129
ran.stopped();   // null, or "Stopped: 1 call needed, 0 left (50 kept spare) until it resets"
```

An all-or-nothing action is refused before it starts unless its most fits. A step-by-step one stops part way when
the next call won't fit, and `stopped()` says why. Only runs that finish are learnt from.

### Learn what work really costs

Some work can't be costed in advance. A live match is 2 calls a refresh (`/live` and `/stats`), but each goal, card
or substitution needs one more (`/events/{n}`), and nobody knows how many there will be. Steward learns it from the
runs it has seen under the same settings label; you only read the result.

```java
steward.likely(LIVE_MATCH, refreshes, settings);   // 132: the average of recent runs
steward.most(LIVE_MATCH, refreshes, settings);     // 141: the highest, for a cautious "does a busy one fit?"
```

| | Calls it really made | Estimate for the next match |
|---|---|---|
| Before any match | | **120**: the declared cost, 2 × 60 refreshes |
| Match 1 (9 goals, cards and subs) | 129 | 120: fewer than 3 runs, still the declared cost |
| Match 2 (21) | 141 | 120 |
| Match 3 (6) | 126 | **about 132**: the average of 129, 141 and 126 |
| Match 11 on | | the average of the last 10 matches |

Change the settings (refresh every 60 s, a new label) and it starts again from the declared cost.

**A learnt cost is an estimate, never a promise.** A busy match costs more than the average, a quiet one less. The
calls *left* are exact (the API's own count); what work *will* cost is not. That's why the lines say "about", and why
the reserve exists. Learning only changes estimates: never a limit, the reserve or your settings. Work whose cost is
known before it starts (5 competitions = 5 calls) doesn't need learning: give it its exact units.

### Add up a day's work

Before starting several jobs, check they all fit together.

```java
steward.plan("scores-api")
        .add(FIXTURES, 5).add(LAST_SEASON, 40)
        .add(LIVE_MATCH, refreshes, settings).add(LIVE_MATCH, refreshes, settings)
        .total().text();   // "309 calls · fits · 593 to spare"
```

### Use spare capacity

For background work that only needs to run when the calls are there: refreshing data nobody asked for yet,
backfilling. Steward says when it's worth the calls: always when there's plenty left, and especially when lots is
unused and the reset is near, since it would go to waste anyway.

```java
Steward.Affordable a = steward.affordable("scores-api", 40, Priority.OPTIONAL);
if (a.yes()) loadLastSeason("PL");                // plenty left: go ahead
if (a.useItOrLoseIt()) refreshSquads();           // lots unused, and the reset is near
```

### Cache what you fetch

The cheapest call is the one you don't make. Your cache sits in front of Steward: a call it answers never reaches
Steward or the API, so it costs nothing.

```mermaid
flowchart LR
    A[Your code] --> C{"In your cache?"}
    C -->|yes| R[The saved answer: no call]
    C -->|no| S{"Steward: enough left?"}
    S -->|yes| API[The API: counted] --> K[Saved in the cache]
    S -->|no| X[Refused, with the reason]
```

Where to keep what you fetch is your app's choice; Steward works with any of these:

| | Survives a restart | In the example |
|---|---|---|
| Spring's `@Cacheable`, in memory | No | this week's fixtures, for an hour |
| `@Cacheable` with Redis ([Spring Boot's caching docs](https://docs.spring.io/spring-boot/reference/io/caching.html)) | Yes | the same, shared by several copies of the app |
| Your own database tables | Yes | past seasons' results: they never change |

With `@Cacheable` (and `@EnableCaching` once), a repeated call with the same arguments gets the saved answer, so no
API call:

```java
@Cacheable("fixtures")
public Fixtures fixtures(String league) {
    return scores.get().uri("/fixtures/{league}", league).retrieve().body(Fixtures.class);   // counted by Steward
}
```

For data that never changes, keep it in your own table and only fetch what isn't there:

```java
public List<Result> results(String league, String season) {
    List<Result> saved = repo.results(league, season);
    if (!saved.isEmpty()) {
        return saved;                                                  // a past season never changes: no call
    }
    List<Result> fetched = Steward.at(Priority.OPTIONAL, () -> fetchAllPages(league, season));   // GET /results...
    repo.save(league, season, fetched);
    return fetched;
}
```
{% endraw %}
