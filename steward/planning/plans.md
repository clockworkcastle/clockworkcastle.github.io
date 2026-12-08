---
title: 'Plans'
permalink: /steward/planning/plans/
nav_order: 1
parent: 'Planning'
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
the API's [usage endpoint](/steward/reference/how-calls-are-counted/#where-remaining-comes-from). Most APIs don't count that against the allowance, but check
yours, and set [`usage-cost`](/steward/apis/allowances/#options) if it does.

Read it four ways:

<div class="tabs-begin"></div>

### Estimate

```java
steward.plan().add(FIXTURES.times(5)).estimate().text();           // "5 calls · 902 remaining · fits 180 times"
steward.plan().add(LAST_SEASON.times(40)).estimate().text();       // "up to 40 calls · 652 remaining · fits 16 times"
steward.plan().add(LIVE_MATCH.every(Duration.ofSeconds(120)).over(Duration.ofHours(2)))
        .estimate().text();                                        // "about 132 calls · 902 remaining · fits 6 times"
```

- **"About"** – the [actual cost](/steward/planning/actual-cost/) of recent runs. **"Up to"** – a ranged action, at its most.
- **Fits N times** – how many more times it fits in what's remaining at its priority, also `estimate().howMany()`.
- **Doesn't fit** – it reads "1000 calls needed, 902 remaining until it resets", `fits()` is `false` and `howMany()` 0.

#### A Day's Work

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

Every job in a plan must be on the same allowance; read the same plan with [`confirmation()`](/steward/planning/plans/#confirmation) to ask
the person first.

#### Fields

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

### Breakdown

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

- **[Calls](/steward/planning/work/#calls)** – every call, the due ones numbered and the others with why not; after `all()`, all of them.
- **A job or an action** – its count and cost, with no calls.
- **After the reset** – its cost line says so: "40 calls after the reset".

Each piece is the same answer [calls](/steward/planning/work/#calls) give on their own (`Calls.Answer`), so whatever shows one can show a
plan's. Like every read of a plan, it makes no calls and holds nothing.

### Confirmation

Before costly work, whether it should be confirmed first, why, and the choices, including something smaller if the
whole job won't fit. Build the [plan](/steward/planning/plans/) as for an estimate, then read it with `confirmation()`:

```java
Offer offer = steward.plan()
        .add(LIVE_MATCH.every(Duration.ofSeconds(120)).over(Duration.ofHours(2)))
        .confirmation();
offer.ask();       // true
offer.why();       // "about 132 calls is 15% of the 902 remaining"
offer.choices();   // "about 132 calls · 902 remaining"
                   // "Not now: starts again at 00:00 UTC"
```

It asks when:

- **It doesn't fit** – at the work's priority.
- **It crosses a line** – it would spend the reserve, or take what's remaining below where optional work stops.
- **It costs a lot** – more than 10% of what's remaining (`askAbove()`; 0 asks every time).

Otherwise `ask()` is false, and the one choice is all of it. The choices:

- **`ALL`** – when it fits: "about 132 calls · 902 remaining".
- **`WHAT_FITS`** – when an "up to" or step-by-step job doesn't fit whole: "20 of the 40 · 20 calls". For several jobs,
  their parts in order (optional ones last), cutting down the one that can be: "902 calls · squads 302 of the 500".
- **`IMPORTANT_ONLY`** – when several jobs don't fit, but do without their optional work: "Only the important parts:
  137 calls".
- **`NOT_NOW`** – always: "Not now: starts again at 00:00 UTC".

Each choice has its `units()` (or several jobs' `items()`) to run. Confirming holds nothing: whatever is picked is
checked again when it runs, so if other work spent the calls meanwhile, the run is refused with its reason.

In a web app, that's two requests: one for the choices, one to run the one picked.

```java
@GetMapping("/api/matches/{id}/follow/confirmation")   // the pop-up: why, and the choices
Offer confirmation(@PathVariable long id) {
    return steward.plan().add(LIVE_MATCH.every(Duration.ofSeconds(seconds)).over(Duration.ofHours(2))).confirmation();
}

@PostMapping("/api/matches/{id}/follow")               // the person chose: run it
Match follow(@PathVariable long id, @RequestParam long count) {
    return steward.run(LIVE_MATCH.times(count), () -> followMatch(id, count)).result();
}
```

#### Options

| In `application.yaml` | In a class | What it sets | Required | Default |
|---|---|---|---|---|
| `ask-above` | `askAbove()` | ask the person before work costing more than this share of what's remaining; 0: every time | no | 0.1 (10%) |

### Run

A plan of [endpoint](/steward/apis/endpoints/) calls, or of calls [defined by hand](/steward/fetching/without-an-interface/), can make them itself: `endpoints.calls(...)` and `fixtures.calls()` are work a plan takes, every call listed, the due ones counted.

```java
Plan refresh = steward.plan()
        .add(endpoints.calls(ScoresApi::fixtures))
        .add(endpoints.calls(ScoresApi::squad));

refresh.estimate().text();         // "16 calls · fits · 886 to spare"
refresh.all().estimate().text();   // "47 calls · fits · 855 to spare": from fresh, for a settings page
refresh.breakdown();               // each call, due or "fetched 2 h ago"
refresh.due();                     // the due calls, for code that makes them itself
refresh.run();                     // makes each due call, saved and noted; the after ones last

endpoints.calls(OddsApi::betWindow).forEach("event", followed).times(3);   // a call per game, 3 windows each
```

`run()` makes all of them or none, unless every endpoint is `@StepByStep`, which stops where the allowance can't take
the next call and says why.

Steward warns about calls through the group's client that aren't any of its interface's methods, and about a call
made again and again while it's fresh: "ScoresApi.fixtures(PL) called 12 times today while fresh: read it from where
it's saved".

<div class="tabs-end"></div>

### Arguments

| Method | Takes | What it adds |
|---|---|---|
| `add` | a [job](/steward/planning/work/#jobs), an action on its own (once), or [calls](/steward/planning/work/#calls) | work to do now |
| `afterTheReset` | a [job](/steward/planning/work/#jobs), an action on its own (once), or [calls](/steward/planning/work/#calls) | work to do after the allowance starts again |
| `all` | – | count every listed call, not only the due ones |

Then read it with `estimate()` (below), `breakdown()` (a list of `Calls.Answer`, one per piece) or
[`confirmation()`](/steward/planning/plans/#confirmation).

For a single cost with no action, `steward.estimate(resource, cost)` takes an allowance's name and a plain cost instead:
`steward.estimate("scores-api", 12).text()` gives "12 calls · 902 remaining".
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/planning/">&larr; Planning</a>
<a href="/steward/planning/work/">Work &rarr;</a>
</nav>
