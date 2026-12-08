---
title: 'Actions'
permalink: /steward/usage/actions/
nav_order: 1
parent: 'Usage'
grand_parent: 'Steward'
---

# Actions

{% raw %}
Name each kind of work once, with your estimate of what one costs, and Steward can price it, check it and learn what it
really costs. Most work is more than one call: a batch across several items, or a job that keeps calling for an hour or two.

```java
static final Action FIXTURES    = Action.of("scores-api", "fixtures", Cost.each(1));    // 1 per competition
static final Action LAST_SEASON = Action.of("scores-api", "last season", Cost.each(1))  // 1 per page of results
        .ranged().at(Priority.OPTIONAL);                                               // up to that many
static final Action LIVE_MATCH  = Action.of("scores-api", "live match", Cost.each(2))   // 2 per refresh: /live, /stats
        .stepByStep();
```

You choose what one is: an item, a page, a refresh. Without `.stepByStep()`, an action is all-or-nothing: refused
before it starts unless its most fits.

An action is a constant: declare it once, then say how many times as a [job](/steward/usage/actions/#jobs) wherever that work comes up:
[Plans](/steward/usage/plans/), [Confirmation](/steward/usage/confirmation/), [Runs](/steward/usage/runs/) (which learn the [actual cost](/steward/usage/actual-cost/)),
[Usage Level](/steward/usage/usage-level/) and [Calls](/steward/usage/calls/). The calls inside are counted either way.

### Jobs

The action is what one costs; the job is how many. Say it the way you know it:

| You know | Write | Such as |
|---|---|---|
| the exact calls | [`Calls`](/steward/usage/calls/) | the competitions due for a refresh: Steward counts them |
| just how many | `.times(count)` | 5 pages of last season |
| how often, for how long | `.every(frequency).over(span)` | a live match: nobody knows its calls in advance |


```java
int count = 5;                                                  // how many this time: 5 competitions
FIXTURES.times(count);

int seconds = 120;                                              // refresh every 120 s
LIVE_MATCH.every(Duration.ofSeconds(seconds)).over(Duration.ofHours(2));   // for 2 hours: 60 refreshes
```

- **Once** – an action on its own counts as one: `.add(DAILY_SYNC)`.
- **Repeated work** – `every(...).over(...)` works out the count (rounded down, at least 1), and its
  [actual cost](/steward/usage/actual-cost/) is learnt separately for each frequency.
- **A setting that changes how many** – work out the count in your app and pass it to `times(count)`.
- **A setting that changes what one costs** – declare another action, such as one with full detail and one without, and
  pick the one the setting asks for.

### Arguments

In the order `Action.of(...)` takes them:

| # | Argument | What it sets | Required |
|---|---|---|---|
| 1 | `resource` | which allowance it spends (such as `"scores-api"`) | yes |
| 2 | `name` | its name, shown in estimates, confirmations and breakdowns (such as `"live match"`) | yes |
| 3 | `estimatedCost` | your estimated cost: `Cost.fixed(2)` (2 calls), `Cost.each(1)` (1 each), `Cost.each(1).plus(2)` (2 plus 1 each); runs then learn the [actual cost](/steward/usage/actual-cost/) | yes |

### Options

| In code | What it sets | Required | Default |
|---|---|---|---|
| `.at(priority)` | the [priority](/steward/usage/priorities/) it runs at | no | `Priority.NORMAL` |
| `.every(frequency).over(span)` | a job: repeated at this frequency for this long | no | once |
| `.ranged()` | the count is the most: "up to 40 calls" | no | exactly the count |
| `.reserved()` | [holds its likely cost](/steward/usage/runs/) while it runs, so other work can't take it | no | holds nothing |
| `.stepByStep()` | each call checked; it stops when the next won't fit | no | all-or-nothing |
| `.times(count)` | a job: this many | no | once |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/">&larr; Usage</a>
<a href="/steward/usage/actual-cost/">Actual Cost &rarr;</a>
</nav>
