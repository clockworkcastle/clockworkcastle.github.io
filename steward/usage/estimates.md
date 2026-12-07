---
title: 'Estimates'
permalink: /steward/usage/estimates/
nav_order: 5
parent: 'Usage'
grand_parent: 'Steward'
---

# Estimates

{% raw %}
What work will cost before it runs, and whether it fits the allowance: to check a job before starting it, or to show
its cost in your app.

Asking for an estimate is free: it never spends anything. If Steward's number is more than 15 minutes old, it may
first ask the API's [usage endpoint](/steward/how-calls-are-counted/where-remaining-comes-from/). Most APIs don't count that against the allowance,
but check yours, and set [`usage-cost`](/steward/set-up/allowances/#options) if it does.

```java
int refreshes = 120 / 2;               // a 2-hour match, one refresh every 2 minutes: 60 refreshes (2 calls each)
String settings = "refresh 120 s";     // what the cost depends on: refreshing every 60 s would cost more

steward.estimate(FIXTURES, 5, null).text();                   // "5 calls · 902 remaining"
steward.estimate(LAST_SEASON, 40, null).text();               // "up to 40 calls · 652 remaining" (optional: above 30%)
steward.estimate(LIVE_MATCH, refreshes, settings).text();     // "about 132 calls · 902 remaining"
```

- **The number** – your [estimated cost](/steward/usage/actions/) × the units, until runs give an [actual cost](/steward/usage/actual-cost/); then
  "about" and the average of recent runs. **"Up to"** – a ranged action, at its most.
- **Doesn't fit** – it reads "1000 calls needed, 902 remaining until it resets", and `estimate(...).fits()` is `false`.

### How Many More Fit

For a line like "you can do this about 6 more times today": what's remaining at the action's priority, divided by what
one run costs (the actual cost once there is one).

```java
steward.room(LIVE_MATCH, refreshes, settings).text();         // "about 6 more (132 calls each, 902 remaining)"
steward.room(LIVE_MATCH, refreshes, settings).times();        // 6
```

### A Day's Work

Before starting several jobs, check they all fit together:

```java
steward.plan("scores-api")
        .add(FIXTURES, 5).add(LAST_SEASON, 40)
        .add(LIVE_MATCH, refreshes, settings).add(LIVE_MATCH, refreshes, settings)
        .total().text();   // "309 calls · fits · 593 to spare"
```

Work that will run after the allowance starts again counts against the next period, not this one:

```java
steward.plan("scores-api")
        .add(FIXTURES, 5)
        .afterTheReset(LAST_SEASON, 40, null)   // tonight's backfill, after midnight UTC
        .total().afterTheReset();               // 40: checked against tomorrow's 950
```

### Arguments

`estimate`, `room` and a plan's `add` and `afterTheReset` all take them in this order:

| # | Argument | What it is | Required |
|---|---|---|---|
| 1 | `action` | the [action](/steward/usage/actions/), such as `LIVE_MATCH` | yes |
| 2 | `units` | how many this time, such as 60 refreshes (spread over the run, not 60 calls at once) | yes |
| 3 | `settings` | any text naming the settings the cost depends on, such as `"refresh 120 s"`, or `null`: [actual costs](/steward/usage/actual-cost/) are learnt per label | no (`add` without it) |

For a single cost with no action, `steward.estimate(resource, cost)` takes an allowance's name and a plain cost instead:
`steward.estimate("scores-api", 12).text()` gives "12 calls · 902 remaining".

### Fields

| Returned by | Field | What it is |
|---|---|---|
| `estimate` | `fits()` | whether it fits now, at the action's priority |
| `estimate` | `cost()` | what it would cost |
| `estimate` | `remaining()` | what's available to it now |
| `estimate` | `text()` | its line, such as "about 132 calls · 902 remaining" |
| `room` | `times()` | how many more runs fit |
| `room` | `each()` | what one run costs |
| `room` | `available()` | what's available to them |
| `room` | `text()` | its line, such as "about 6 more (132 calls each, 902 remaining)" |
| `plan(...).total()` | `cost()` | what the plan costs now |
| `plan(...).total()` | `available()` | what's available to it now |
| `plan(...).total()` | `fits()` | whether all of it fits, the next period's part and the optional part too |
| `plan(...).total()` | `afterTheReset()` | what it costs after the reset |
| `plan(...).total()` | `optional()` | how much of it is optional work |
| `plan(...).total()` | `text()` | its line, such as "309 calls · fits · 593 to spare" |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/confirmation/">&larr; Confirmation</a>
<a href="/steward/usage/pooled-allowances/">Pooled Allowances &rarr;</a>
</nav>
