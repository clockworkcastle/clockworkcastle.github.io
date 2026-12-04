---
title: 'Usage'
permalink: /steward/usage/
nav_order: 5
parent: 'Steward'
---

# Usage

{% raw %}
### Priorities

| Priority | Goes while | Football example |
|---|---|---|
| `ESSENTIAL` | anything's left, the reserve too | the live score of the match you're watching |
| `NORMAL` (default) | more than the reserve is left | this week's fixtures |
| `OPTIONAL` | more than 30% is left | last season's results, as a one-off backfill |

```java
Steward.at(Priority.ESSENTIAL, () -> scores.get().uri("/matches/{id}/live", id).retrieve().body(Live.class));
Steward.at(Priority.OPTIONAL, () -> loadLastSeason("PL"));
```

Every guarded call inside counts at that priority.

### What's left

```java
Steward.Now now = steward.now("scores-api");
now.left();        // 588
now.spent();       // 412
now.available();   // 538: left less the reserve
now.resetsAt();    // 2026-12-05T00:00:00Z
now.fromApi();     // true: "left" is the API's own count

steward.all();     // every allowance, for a settings page
steward.estimate("scores-api", 12).text();   // "12 calls · 538 left"
```

### Actions and cost lines

Name what your app does, once, with what it costs:

```java
static final Action FIXTURES   = Action.of("scores-api", "fixtures", Cost.each(1));    // 1 per competition
static final Action LAST_SEASON = Action.of("scores-api", "last season", Cost.each(1))  // 1 per page of results
        .ranged().at(Priority.OPTIONAL);                                              // up to that many
static final Action LIVE_MATCH = Action.of("scores-api", "live match", Cost.each(2))   // 2 per refresh: score, stats
        .stepByStep();
```

| | |
|---|---|
| `Cost.fixed(2)`, `Cost.each(1)`, `Cost.each(1).plus(2)` | 2 calls; 1 per unit; 2 plus 1 per unit |
| `.ranged()` | the units are the most: "up to 40 calls" |
| all-or-nothing (default) | refused before it starts unless its most fits |
| `.stepByStep()` | each call checked; stops when the next won't fit |

**Its cost line**, to show before a button spends anything:

```java
steward.estimate(FIXTURES, 5, null).text();               // "5 calls · 902 left"
steward.estimate(LAST_SEASON, 40, null).text();           // "up to 40 calls · 652 left" (optional: above 30%)
steward.estimate(LIVE_MATCH, 60, "every 2 min").text();   // "about 132 calls · 902 left"
```

**How many more fit**, e.g. "you can watch about 6 more matches today":

```java
steward.room(LIVE_MATCH, 60, "every 2 min").text();       // "about 6 more (132 calls each, 902 left)"
steward.room(LIVE_MATCH, 60, "every 2 min").times();      // 6
```

**Run it**, and every call inside counts towards the run:

```java
Steward.Ran<Match> ran = steward.run(LIVE_MATCH, 60, "every 2 min", () -> followMatch(id));
ran.spent();     // 129
ran.stopped();   // null, or "Stopped: 1 calls needed, 0 left (50 kept spare) until it resets"
```

### Learnt costs

Some work can't be costed in advance. A live match is 2 calls a refresh, but each goal, card or substitution needs
another, and nobody knows how many there will be. So Steward **learns**:

1. Each finished run is recorded with what it really spent, under its settings ("every 2 min"). Settings are yours,
   named as you like: different settings, different records.
2. Until there are 3 runs under those settings, the cost is the declared one: 2 × 60 = 120.
3. From the 3rd run on, it's the **average of the last 10**: "about 132 calls".

**A learnt cost is an estimate, never a promise.** A busy match costs more than the average, a quiet one less. The
calls *left* are exact (the API's own count); what work *will* cost is not. That's why the lines say "about", and
why the reserve exists. Learning only changes estimates: it never changes a limit, the reserve or your settings.

Work whose cost is known before it starts (5 competitions = 5 calls) doesn't need learning: give it its exact
units.

### Plans

Add actions up before they run:

```java
steward.plan("scores-api")
        .add(FIXTURES, 5).add(LAST_SEASON, 40)
        .add(LIVE_MATCH, 60, "every 2 min").add(LIVE_MATCH, 60, "every 2 min")
        .total().text();   // "309 calls · fits · 593 to spare"
```

### Caching

**Your app keeps the data; Steward decides whether to spend on fresh data.** The cheapest call is the one you
don't make: keep what you fetch, and refresh it when the allowance can spare it.

**Where to keep it** (Steward works with any of these):

| | Survives a restart | Notes |
|---|---|---|
| Spring's `@Cacheable`, in memory (default, or Caffeine) | No | One annotation on a method |
| `@Cacheable` with Redis | Yes | A separate server to run |
| Your own database tables | Yes | Works offline; you write the save and load |

`@Cacheable` goes on a method: the next call with the same arguments gets the remembered answer, so no API call.

```java
@Cacheable("fixtures")
public Fixtures fixtures(String league) {
    return scores.get().uri("/fixtures/{league}", league).retrieve().body(Fixtures.class);   // guarded: counted
}
```

**When to refresh** is Steward's part. Ask before spending on optional work:

```java
Steward.Affordable a = steward.affordable("scores-api", 40, Priority.OPTIONAL);
if (a.yes()) loadLastSeason("PL");                // plenty left: go ahead
if (a.useItOrLoseIt()) refreshSquads();           // lots unused, and the reset is near
```

### Beyond HTTP APIs

Anything with a limit and a period fits: a hosted database's row reads, an AI model's tokens a month, emails a day,
CI minutes, even money ("£5 a month", in pence). Declare it with its unit, and spend through Steward around the work.

**Example: a free hosted database** that allows 50,000 row reads a day:

```java
@Component
class DatabaseAllowance implements Allowance {
    public String resource() { return "football-db"; }
    public String label()  { return "Hosted database"; }
    public String unit()   { return "reads"; }
    public long limit()    { return 50_000; }
    public Period period() { return Period.DAY; }
}
```

Wrap the queries. The cost can come from the answer: here, the rows read.

```java
List<Result> results = steward.spend("football-db", 100, () -> repo.results(team), List::size);
```

Or **guard the method itself** with `@Spends`: every call is checked and counted, as the HTTP guard does. It works
on any Spring bean's method (a repository, an email sender, an AI client); a call that throws spends nothing:

```java
@Spends(resource = "football-db", cost = 1, priority = Priority.OPTIONAL)
public List<Result> lastSeason(String league) { ... }
```

Priorities, actions, learnt costs and caching all work the same.

**Other apps it suits:**

| App | Limited resource | Essential | Optional |
|---|---|---|---|
| Train times | a timetable API's calls a day | departures from the station you're at | tomorrow's timetables |
| Weather alerts | a forecast API's calls a day | a severe-weather check | the 10-day forecast |
| AI assistant | an AI model's tokens a month | answering the user | summarising old notes |
| Newsletter | emails a day | password resets | the weekly digest |
{% endraw %}
