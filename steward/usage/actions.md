---
title: 'Actions'
permalink: /steward/usage/actions/
nav_order: 3
parent: 'Usage'
grand_parent: 'Steward'
---

# Actions

{% raw %}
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
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/allowance-tracking/">&larr; Allowance Tracking</a>
<a href="/steward/usage/estimates/">Estimates &rarr;</a>
</nav>
