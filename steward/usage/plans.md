---
title: 'Plans'
permalink: /steward/usage/plans/
nav_order: 7
parent: 'Usage'
grand_parent: 'Steward'
---

# Plans

{% raw %}
The work you're about to do, piece by piece, read before it runs: what it will cost and whether it fits, what it's made
of, or what to ask the person. To check work before starting it, or to show its cost in your app.

```
steward.plan()                 an empty plan
   .add(...)  .add(...)        what you're about to do: calls, times(count), every(…).over(…), or an action (once)
   .afterTheReset(...)         work for after the allowance starts again
   .all()                      count every listed call, not only the due ones
   then read it as
   .estimate()                 what it costs, whether it fits, how many times
   .breakdown()                each piece, and for calls every call, due or not
   .confirmation()             the choices to put to the person
```

A plan starts empty and `add` is the one way in, so it can be built step by step:

```java
Plan plan = steward.plan();
if (settings.fixtures()) plan.add(fixtures);
if (settings.live())     plan.add(LIVE_MATCH.every(Duration.ofSeconds(seconds)).over(Duration.ofHours(2)));
plan.estimate();
```

Reading a plan is free: it never spends anything. If Steward's number is more than 15 minutes old, it may first ask
the API's [usage endpoint](/steward/how-calls-are-counted/where-remaining-comes-from/). Most APIs don't count that against the allowance, but check
yours, and set [`usage-cost`](/steward/endpoints/options/) if it does.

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

### What It's Made Of

`breakdown()` reads the plan piece by piece, in the order added, for a person who wants to see what makes up a cost:

```java
steward.plan()
        .add(fixtures)                                                               // calls: 3 listed, 2 due
        .add(LIVE_MATCH.every(Duration.ofSeconds(120)).over(Duration.ofHours(2)))   // a job
        .breakdown();
// fixtures     2 calls (2 due of 3)   1. Premier League · fixtures, 2. Championship · fixtures,
//                                     FA Cup · fixtures (not due: saved today)
// live match   about 132 calls (60)   no calls listed: none are known in advance
```

- **[Calls](/steward/usage/calls/)** – every call, the due ones numbered and the others with why not; after `all()`, all of them.
- **A job or an action** – its count and cost, with no calls.
- **After the reset** – its cost line says so: "40 calls after the reset".

Each piece is the same answer [calls](/steward/usage/calls/) give on their own (`Calls.Answer`), so whatever shows one can show a
plan's. Like every read of a plan, it makes no calls and holds nothing.

### Arguments

| Method | Takes | What it adds |
|---|---|---|
| `add` | a [job](/steward/usage/actions/#jobs), an action on its own (once), or [calls](/steward/usage/calls/) | work to do now |
| `afterTheReset` | a [job](/steward/usage/actions/#jobs), an action on its own (once), or [calls](/steward/usage/calls/) | work to do after the allowance starts again |
| `all` | – | count every listed call, not only the due ones |

Then read it with `estimate()` (below), `breakdown()` (a list of `Calls.Answer`, one per piece) or
[`confirmation()`](/steward/usage/confirmation/).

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
<a href="/steward/usage/exception-handling/">&larr; Exception Handling</a>
<a href="/steward/usage/pooled-allowances/">Pooled Allowances &rarr;</a>
</nav>
