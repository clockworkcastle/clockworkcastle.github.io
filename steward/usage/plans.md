---
title: 'Plans'
permalink: /steward/usage/plans/
nav_order: 6
parent: 'Usage'
grand_parent: 'Steward'
---

# Plans

{% raw %}
The work you're about to do, job by job: what it will cost, whether it fits and how many times, before it runs. To
check work before starting it, or to show its cost in your app.

Reading a plan is free: it never spends anything. If Steward's number is more than 15 minutes old, it may first ask
the API's [usage endpoint](/steward/how-calls-are-counted/where-remaining-comes-from/). Most APIs don't count that against the allowance, but check
yours, and set [`usage-cost`](/steward/set-up/allowances/#options) if it does.

```java
steward.plan().add(FIXTURES.times(5)).estimate().text();           // "5 calls · 902 remaining · fits 180 times"
steward.plan().add(LAST_SEASON.times(40)).estimate().text();       // "up to 40 calls · 652 remaining · fits 16 times"
steward.plan().add(LIVE_MATCH.every(Duration.ofSeconds(120)).over(Duration.ofHours(2)))
        .estimate().text();                                        // "about 132 calls · 902 remaining · fits 6 times"
```

- **"About"** – the [actual cost](/steward/usage/actual-cost/) of recent runs. **"Up to"** – a ranged action, at its most.
- **Fits N times** – how many more times it fits in what's remaining at its priority, also `estimate().howMany()`.
- **Doesn't fit** – it reads "1000 calls needed, 902 remaining until it resets", `fits()` is `false` and `howMany()` 0.

### A Day's Work

Add every job to the same plan to check they all fit together:

```java
steward.plan()
        .add(FIXTURES.times(5))
        .add(LAST_SEASON.times(40))
        .add(LIVE_MATCH.every(Duration.ofSeconds(120)).over(Duration.ofHours(2)))
        .add(LIVE_MATCH.every(Duration.ofSeconds(120)).over(Duration.ofHours(2)))
        .estimate().text();   // "309 calls · fits · 593 to spare"
```

Work that will run after the allowance starts again counts against the next period, not this one:

```java
steward.plan()
        .add(FIXTURES.times(5))
        .afterTheReset(LAST_SEASON.times(40))   // tonight's backfill, after midnight UTC
        .estimate().afterTheReset();            // 40: checked against tomorrow's 950
```

Every job in a plan must be on the same allowance; read the same plan with [`confirmation()`](/steward/usage/confirmation/) to ask
the person first.

### Arguments

| Method | Takes | What it adds |
|---|---|---|
| `add` | a [job](/steward/usage/actions/#jobs), an action on its own (once), or [calls](/steward/usage/calls/) | work to do now |
| `afterTheReset` | a [job](/steward/usage/actions/#jobs), an action on its own (once), or [calls](/steward/usage/calls/) | work to do after the allowance starts again |
| `all` | – | count every listed call, not only the due ones |

For a single cost with no action, `steward.estimate(resource, cost)` takes an allowance's name and a plain cost instead:
`steward.estimate("scores-api", 12).text()` gives "12 calls · 902 remaining".

### Fields

What `estimate()` returns:

| Field | What it is |
|---|---|
| `afterTheReset()` | what it costs after the reset |
| `cost()` | what it costs now |
| `fits()` | whether all of it fits, the next period's part and the optional part too |
| `howMany()` | how many times it fits in what's remaining (0: it doesn't) |
| `optional()` | how much of it is optional work |
| `remaining()` | what's remaining to it now, at its priority |
| `text()` | its line: one job's, such as "about 132 calls · 902 remaining · fits 6 times", or several jobs' together, such as "309 calls · fits · 593 to spare" |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/confirmation/">&larr; Confirmation</a>
<a href="/steward/usage/pooled-allowances/">Pooled Allowances &rarr;</a>
</nav>
