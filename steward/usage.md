---
title: 'Usage'
permalink: /steward/usage/
nav_order: 6
parent: 'Steward'
---

# Usage

{% raw %}
### Priorities

Three priorities say what matters most:

| Priority | Goes while | Football example |
|---|---|---|
| `ESSENTIAL` | anything's left, the reserve too | the live score of the match you're watching |
| `NORMAL` (default) | more than the reserve is left | this week's fixtures |
| `OPTIONAL` | more than 30% is left | last season's results, as a one-off backfill |

Wrap work in `Steward.at(...)`. Every call made inside it, however deep in your code, is checked at that priority.
Calls outside any `Steward.at` are `NORMAL`.

```java
Steward.at(Priority.ESSENTIAL, () -> liveScore(matchId));    // may spend the 50 kept spare
Steward.at(Priority.OPTIONAL, () -> loadLastSeason("PL"));   // stops once 30% is left
```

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

Name what your app does, once, with what it costs **per unit**. You choose the unit: a competition, a page, a
refresh.

```java
static final Action FIXTURES    = Action.of("scores-api", "fixtures", Cost.each(1));    // 1 per competition
static final Action LAST_SEASON = Action.of("scores-api", "last season", Cost.each(1))  // 1 per page of results
        .ranged().at(Priority.OPTIONAL);                                               // up to that many
static final Action LIVE_MATCH  = Action.of("scores-api", "live match", Cost.each(2))   // 2 per refresh: score, stats
        .stepByStep();
```

| | |
|---|---|
| `Cost.fixed(2)`, `Cost.each(1)`, `Cost.each(1).plus(2)` | 2 calls; 1 per unit; 2 plus 1 per unit |
| `.ranged()` | the units are the most: "up to 40 calls" |
| all-or-nothing (default) | refused before it starts unless its most fits |
| `.stepByStep()` | each call checked; stops when the next won't fit |

**Its cost line**, to show before a button spends anything. You pass how many units, and a **settings label**: any
text naming the settings the cost depends on. Steward keeps learnt costs per label (next section).

```java
int refreshes = 60;                    // a 2-hour match, refreshed every 120 seconds
String settings = "refresh 120 s";     // your label: refreshing every 60 s would cost more, so it's learnt apart

steward.estimate(FIXTURES, 5, null).text();                   // "5 calls · 902 left"
steward.estimate(LAST_SEASON, 40, null).text();               // "up to 40 calls · 652 left" (optional: above 30%)
steward.estimate(LIVE_MATCH, refreshes, settings).text();     // "about 132 calls · 902 left" (learnt)
```

**How many more fit**, e.g. "you can watch about 6 more matches today":

```java
steward.room(LIVE_MATCH, refreshes, settings).text();         // "about 6 more (132 calls each, 902 left)"
steward.room(LIVE_MATCH, refreshes, settings).times();        // 6
```

**Run it**, and every call inside counts towards the run:

```java
Steward.Ran<Match> ran = steward.run(LIVE_MATCH, refreshes, settings, () -> followMatch(id));
ran.spent();     // 129
ran.stopped();   // null, or "Stopped: 1 calls needed, 0 left (50 kept spare) until it resets"
```

### Learnt costs

Some work can't be costed in advance. A live match is 2 calls a refresh (score and stats), but each goal, card or
substitution needs one more call, and nobody knows how many there will be. So Steward **learns** from the runs it
has seen under the same settings label:

| | Calls it really made | Estimate for the next match |
|---|---|---|
| Before any match | | **120**: the declared cost, 2 × 60 refreshes |
| Match 1 (9 goals, cards and subs) | 129 | 120: fewer than 3 runs, still the declared cost |
| Match 2 (21) | 141 | 120 |
| Match 3 (6) | 126 | **about 132**: the average of 129, 141 and 126 |
| Match 11 on | | the average of the last 10 matches |

Change the settings (refresh every 60 s, a new label) and it starts again from the declared cost.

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
        .add(LIVE_MATCH, refreshes, settings).add(LIVE_MATCH, refreshes, settings)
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
    return scores.get().uri("/fixtures/{league}", league).retrieve().body(Fixtures.class);   // counted
}
```

**When to refresh** is Steward's part. Ask before spending on optional work:

```java
Steward.Affordable a = steward.affordable("scores-api", 40, Priority.OPTIONAL);
if (a.yes()) loadLastSeason("PL");                // plenty left: go ahead
if (a.useItOrLoseIt()) refreshSquads();           // lots unused, and the reset is near
```
{% endraw %}
