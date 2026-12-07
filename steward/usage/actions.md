---
title: 'Actions'
permalink: /steward/usage/actions/
nav_order: 1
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

You choose the unit: a competition, a page, a refresh. Without `.stepByStep()`, an action is all-or-nothing: refused
before it starts unless its most fits.

An action is a constant: declare it once, then pass it, with how many units this time, wherever that work comes up:
[Estimates](/steward/usage/estimates/), [Ask First](/steward/usage/ask-first/), [Runs](/steward/usage/runs/) (which teach [Learnt Costs](/steward/usage/learnt-costs/)),
[Usage Level](/steward/usage/usage-level/) and [What Work Calls](/steward/usage/what-work-calls/). The calls inside are counted either way.

### Arguments

| In code | What it sets | Required | Default |
|---|---|---|---|
| `cost` | what it costs: `Cost.fixed(2)` (2 calls), `Cost.each(1)` (1 per unit), `Cost.each(1).plus(2)` (2 plus 1 per unit) | yes | – |
| `name` | its name, shown in estimates, offers and breakdowns (such as `"live match"`) | yes | – |
| `resource` | which allowance it spends (such as `"scores-api"`) | yes | – |

### Options

| In code | What it sets | Required | Default |
|---|---|---|---|
| `.at(priority)` | the priority it runs at ([Priorities](/steward/usage/priorities/)) | no | `NORMAL` |
| `.ranged()` | the units are the most: "up to 40 calls" | no | exactly the units |
| `.reserved()` | holds its likely cost while it runs, so other work can't take it ([Pooled Allowances](/steward/usage/pooled-allowances/)) | no | holds nothing |
| `.stepByStep()` | each call checked; it stops when the next won't fit | no | all-or-nothing |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/">&larr; Usage</a>
<a href="/steward/usage/allowance-tracking/">Allowance Tracking &rarr;</a>
</nav>
