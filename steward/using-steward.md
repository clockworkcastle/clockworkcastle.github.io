---
title: 'Using Steward'
permalink: /steward/using-steward/
nav_order: 4
parent: 'Steward'
---

# Using Steward

{% raw %}
One section per feature, in the order of the list on the first page. The numbers are the football app part way
through a day: 952 of its 1,000 calls left, 50 of them kept spare.

### Priorities

Run work at a priority, and when a limit runs low the less important work stops first: the live score someone is
watching goes on, a backfill of last season's results waits.

```java
Steward.at(Priority.ESSENTIAL, () -> liveScore(matchId));    // GET /matches/{id}/live: may spend the 50 kept spare
Steward.at(Priority.OPTIONAL, () -> loadLastSeason("PL"));   // GET /results pages: stops once 30% is left
```

Every call made inside `Steward.at(...)`, however deep in your code, is checked at that priority. Calls outside it
are `NORMAL`.

- **`ESSENTIAL`** – goes while anything's left, the reserve too. The live score of the match being watched.
- **`NORMAL`** (default) – goes while more than the reserve is left. This week's fixtures.
- **`OPTIONAL`** – goes while more than 30% is left. Last season's results, as a one-off backfill.

With 1,000 a day, 50 kept spare and optional work stopping at 30%, each priority may spend down to its own line:

```mermaid
flowchart LR
    A["1,000 left"] -->|optional work stops at 300| B["300 left"]
    B -->|normal work stops at 50| C["50 left: the reserve"]
    C -->|only essential work| D["0 left"]
```

At 0 Steward stops, even for essential work. It doesn't send calls and wait for the API to refuse them, because some
APIs don't refuse past their free amount: they bill for it (Google Maps Platform, for one). The reserve and the 30%
are set per allowance (`reserve()`, `optionalFloor()`: [Configuration](/steward/configuration/)).

### Usage tracking

What's been spent, what's left and when it starts again: for a settings page, a status bar or a usage box.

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

These are plain reads: they never call the API. Where the count comes from is in
[How calls are counted](/steward/how-calls-are-counted/), and what each warning means in [Warnings](/steward/warnings/).

### Actions

Name each kind of work once, with what it costs per unit, and Steward can price it, check it and learn what it
really costs. Most work is more than one call: a refresh across five competitions, following a match for two hours.

```java
static final Action FIXTURES    = Action.of("scores-api", "fixtures", Cost.each(1));    // 1 per competition
static final Action LAST_SEASON = Action.of("scores-api", "last season", Cost.each(1))  // 1 per page of results
        .ranged().at(Priority.OPTIONAL);                                               // up to that many
static final Action LIVE_MATCH  = Action.of("scores-api", "live match", Cost.each(2))   // 2 per refresh: /live, /stats
        .stepByStep();
```

You choose the unit: a competition, a page, a refresh.

- **`Cost.fixed(2)`, `Cost.each(1)`, `Cost.each(1).plus(2)`** – 2 calls; 1 per unit; 2 plus 1 per unit.
- **`.ranged()`** – the units are the most: "up to 40 calls".
- **All-or-nothing** (default) – refused before it starts unless its most fits.
- **`.stepByStep()`** – each call checked; it stops when the next won't fit.
- **`.at(priority)`** – the priority it runs at (default `NORMAL`).

### Estimates

What work will cost before it runs, and whether it fits: for a button's label, or a job's check.

```java
int refreshes = 120 / 2;               // a 2-hour match, one refresh every 2 minutes: 60 refreshes (2 calls each)
String settings = "refresh 120 s";     // what the cost depends on: refreshing every 60 s would cost more

steward.estimate(FIXTURES, 5, null).text();                   // "5 calls · 902 left"
steward.estimate(LAST_SEASON, 40, null).text();               // "up to 40 calls · 652 left" (optional: above 30%)
steward.estimate(LIVE_MATCH, refreshes, settings).text();     // "about 132 calls · 902 left"
```

- **Units** – how many: here 60 refreshes, spread over the match, not 60 calls at once.
- **Settings label** – any text naming the settings the cost depends on, or `null`.
- **"Up to"** – a ranged action, at its most. **"About"** – a learnt cost ([Learnt costs](/steward/using-steward/#learnt-costs)).
- **Doesn't fit** – it reads "1000 calls needed, 902 left until it resets", and `estimate(...).fits()` is `false`.

For a single cost with no action: `steward.estimate("scores-api", 12).text()` gives "12 calls · 902 left".

#### How many more fit

For a line like "you can watch about 6 more matches today": what's left at the action's priority, divided by what
one run costs (the learnt cost once there is one).

```java
steward.room(LIVE_MATCH, refreshes, settings).text();         // "about 6 more (132 calls each, 902 left)"
steward.room(LIVE_MATCH, refreshes, settings).times();        // 6
```

#### A day's work

Before starting several jobs, check they all fit together:

```java
steward.plan("scores-api")
        .add(FIXTURES, 5).add(LAST_SEASON, 40)
        .add(LIVE_MATCH, refreshes, settings).add(LIVE_MATCH, refreshes, settings)
        .total().text();   // "309 calls · fits · 593 to spare"
```

### Ask first

Before costly work a person starts (a button, a page), ask them first, and offer something smaller if the whole job
won't fit. Steward says whether to ask, why, and the choices; showing them is your app's job.

```java
Offer offer = steward.offer(LIVE_MATCH, refreshes, settings);
offer.ask();       // true
offer.why();       // "about 132 calls is 15% of the 902 left"
offer.choices();   // "about 132 calls · 902 left"
                   // "Not now: starts again at 00:00 UTC"
```

It asks when:

- **It doesn't fit** – at the work's priority.
- **It crosses a line** – it would spend the reserve, or take what's left below where optional work stops.
- **It costs a lot** – more than 10% of what's left (`askAbove()`; 0 asks every time).

Otherwise `ask()` is false, and the one choice is all of it. The choices:

- **`ALL`** – when it fits: "about 132 calls · 902 left".
- **`WHAT_FITS`** – when an "up to" or step-by-step action doesn't fit whole: "20 of the 40 · 20 calls".
- **`IMPORTANT_ONLY`** – when a plan doesn't fit, but does without its optional work (`plan.offer()`): "Only the
  important parts: 137 calls".
- **`NOT_NOW`** – always: "Not now: starts again at 00:00 UTC".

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

### Runs

Run work through Steward, so every call inside counts towards it and its real cost is learnt.

```java
Steward.Ran<Match> ran = steward.run(LIVE_MATCH, refreshes, settings, () -> followMatch(id));
ran.spent();     // 129
ran.stopped();   // null, or "Stopped: 1 call needed, 0 left (50 kept spare) until it resets"
```

- **All-or-nothing** – refused before it starts unless its most fits.
- **Step-by-step** – stops part way when the next call won't fit, and `stopped()` says why.

Only runs that finish are learnt from.

### Learnt costs

What work really costs, learnt from its runs, for work that can't be costed in advance. A live match is 2 calls a
refresh (`/live` and `/stats`), but each goal, card or substitution needs one more (`/events/{n}`), and nobody knows
how many there will be.

```java
steward.likely(LIVE_MATCH, refreshes, settings);   // 132: the average of recent runs
steward.most(LIVE_MATCH, refreshes, settings);     // 141: the highest, for a cautious "does a busy one fit?"
```

Steward learns from the runs it has seen under the same settings label; you only read the result:

| | Calls it really made | Estimate for the next match |
|---|---|---|
| Before any match | | **120**: the declared cost, 2 × 60 refreshes |
| Match 1 (9 goals, cards and subs) | 129 | 120: fewer than 3 runs, still the declared cost |
| Match 2 (21) | 141 | 120 |
| Match 3 (6) | 126 | **about 132**: the average of 129, 141 and 126 |
| Match 11 on | | the average of the last 10 matches |

- **New settings** – change them (refresh every 60 s, a new label) and it starts again from the declared cost.
- **An estimate, never a promise** – a busy match costs more than the average, a quiet one less. The calls *left* are
  exact; what work *will* cost is not. That's why the lines say "about", and why the reserve exists.
- **Only estimates change** – never a limit, the reserve or your settings.
- **Known costs need no learning** – 5 competitions = 5 calls: give it its exact units.

### Spare capacity

Background work that only needs to run when the calls are there (refreshing data nobody asked for yet, backfilling)
can ask whether now is a good time:

```java
Steward.Affordable a = steward.affordable("scores-api", 40, Priority.OPTIONAL);
if (a.yes()) loadLastSeason("PL");                // plenty left: go ahead
if (a.useItOrLoseIt()) refreshSquads();           // lots unused, and the reset is near
```

- **`yes()`** – there's plenty left at that priority.
- **`useItOrLoseIt()`** – lots is unused and the reset is near: it would go to waste anyway.

### Caching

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

With `@Cacheable` (and `@EnableCaching` once), a repeated call with the same arguments gets the saved answer:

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
