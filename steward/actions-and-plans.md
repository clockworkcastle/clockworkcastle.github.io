---
title: 'Actions and plans'
permalink: /steward/actions-and-plans/
nav_order: 7
parent: 'Steward'
---

# Actions and plans

{% raw %}
Name what your app does, once, with what it costs:

```java
static final Action ROUTE      = Action.of("trains-api", "route", Cost.fixed(2));
static final Action TIMETABLES = Action.of("trains-api", "timetables", Cost.each(1))   // 1 per station
        .ranged().at(Priority.OPTIONAL);                                              // up to that many
static final Action LIVE_BOARD = Action.of("trains-api", "live board", Cost.each(1))   // 1 per refresh
        .stepByStep();
```

| | |
|---|---|
| `Cost.fixed(2)`, `Cost.each(1)`, `Cost.each(1).plus(2)` | 2 calls; 1 per unit; 2 plus 1 per unit |
| `.ranged()` | the units are the most: "up to 40 calls" |
| all-or-nothing (default) | refused before it starts unless its most fits |
| `.stepByStep()` | each call checked; stops when the next won't fit |

**Its cost line**, before a button spends anything:

```java
steward.estimate(TIMETABLES, 40, null).text();            // "up to 40 calls · 652 left" (optional: above 30%)
steward.estimate(LIVE_BOARD, 60, "every 1 min").text();   // "about 57 calls · 902 left"
```

**How many more fit**, e.g. "you can watch about 15 more boards today":

```java
steward.room(LIVE_BOARD, 60, "every 1 min").text();       // "about 15 more (57 calls each, 902 left)"
steward.room(LIVE_BOARD, 60, "every 1 min").times();      // 15
```

"About" means learnt: once an action has run 3 times under the same settings, its cost is the average of its last 10
runs. Settings are yours, named as you like.

**Run it**, and every call inside counts towards the run:

```java
Steward.Ran<Board> ran = steward.run(LIVE_BOARD, 60, "every 1 min", () -> followBoard(station));
ran.spent();     // 57
ran.stopped();   // null, or "Stopped: 1 calls needed, 0 left (50 kept spare) until it resets"
```

**Plans** add actions up before they run:

```java
steward.plan("trains-api")
        .add(ROUTE, 1).add(TIMETABLES, 40)
        .add(LIVE_BOARD, 60, "every 1 min").add(LIVE_BOARD, 60, "every 1 min")
        .total().text();   // "156 calls · fits · 746 to spare"
```
{% endraw %}
