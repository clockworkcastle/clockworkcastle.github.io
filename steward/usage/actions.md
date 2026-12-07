---
title: 'Actions'
permalink: /steward/usage/actions/
nav_order: 1
parent: 'Usage'
grand_parent: 'Steward'
---

# Actions

{% raw %}
Name each kind of work once, with your estimate of what it costs per unit, and Steward can price it, check it and learn what it
really costs. Most work is more than one call: a batch across several items, or a job that keeps calling for an hour or two.

```java
static final Action FIXTURES    = Action.of("scores-api", "fixtures", Cost.each(1));    // 1 per competition
static final Action LAST_SEASON = Action.of("scores-api", "last season", Cost.each(1))  // 1 per page of results
        .ranged().at(Priority.OPTIONAL);                                               // up to that many
static final Action LIVE_MATCH  = Action.of("scores-api", "live match", Cost.each(2))   // 2 per refresh: /live, /stats
        .stepByStep();
```

You choose the unit: an item, a page, a refresh. Without `.stepByStep()`, an action is all-or-nothing: refused
before it starts unless its most fits.

An action is a constant: declare it once, then pass it, with how many units this time, wherever that work comes up:
[Estimates](/steward/usage/estimates/), [Confirmation](/steward/usage/confirmation/), [Runs](/steward/usage/runs/) (which learn the [actual cost](/steward/usage/actual-cost/)),
[Usage Level](/steward/usage/usage-level/) and [What Work Calls](/steward/usage/what-work-calls/). The calls inside are counted either way.

### Arguments

In the order `Action.of(...)` takes them:

| # | Argument | What it sets | Required |
|---|---|---|---|
| 1 | `resource` | which allowance it spends (such as `"scores-api"`) | yes |
| 2 | `name` | its name, shown in estimates, offers and breakdowns (such as `"live match"`) | yes |
| 3 | `estimatedCost` | your estimated cost: `Cost.fixed(2)` (2 calls), `Cost.each(1)` (1 per unit), `Cost.each(1).plus(2)` (2 plus 1 per unit); runs then learn the [actual cost](/steward/usage/actual-cost/) | yes |

### Options

| In code | What it sets | Required | Default |
|---|---|---|---|
| `.at(priority)` | the [priority](/steward/usage/priorities/) it runs at | no | `NORMAL` |
| `.ranged()` | the units are the most: "up to 40 calls" | no | exactly the units |
| `.reserved()` | [holds its likely cost](/steward/usage/runs/) while it runs, so other work can't take it | no | holds nothing |
| `.stepByStep()` | each call checked; it stops when the next won't fit | no | all-or-nothing |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/">&larr; Usage</a>
<a href="/steward/usage/actual-cost/">Actual Cost &rarr;</a>
</nav>
