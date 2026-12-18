---
title: 'Plans'
permalink: /steward/usage/plan/plans/
nav_order: 1
parent: 'Plan'
grand_parent: 'Usage'
---

# Plans

{% raw %}
The work you're about to do, piece by piece, read before it runs: what it will cost and whether it fits, what it's made
of, or what to ask the person. To check work before starting it, or to show its cost in your app.

A plan starts empty and `add` is the one way in, so it can be built step by step:

<div class="code-tabs-begin"></div>

```java
Plan plan = steward.plan();
if (settings.fixtures()) plan.add(fixtures);
if (settings.live())     plan.add(new LiveMatch().every(Duration.ofSeconds(seconds)).over(Duration.ofHours(2)));
plan.estimate();
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

#### Methods

| Method | Takes | What it does |
|---|---|---|
| `add` | a [job](/steward/usage/plan/work/#jobs), an action on its own (once), or [calls](/steward/usage/plan/work/#calls) | adds work to do now |
| `afterTheReset` | a [job](/steward/usage/plan/work/#jobs), an action on its own (once), or [calls](/steward/usage/plan/work/#calls) | adds work to do after the allowance starts again |
| `all` | – | counts every listed call, not only the due ones |
| `breakdown` | – | reads it piece by piece, and every call, due or not ([Breakdown](/steward/usage/plan/plans/#breakdown)) |
| `estimate` | – | whether it's affordable, what it costs, how many times it fits, and the choices to put to the person ([Estimate](/steward/usage/plan/plans/#estimate), [Asking First](/steward/usage/plan/plans/#asking-first)) |

<div class="code-tabs-end"></div>

Reading a plan is free: it never spends anything. If Steward's number is more than 15 minutes old, it may first ask
the API's [usage endpoint](/steward/configuration/allowances/usage-check/). Most APIs don't count that against the allowance, but check
yours, and set [`usage-cost`](/steward/configuration/allowances/) if it does.

Read it four ways:

<div class="tabs-begin"></div>

### Estimate

<div class="code-tabs-begin"></div>

```java
steward.plan().add(new Fixtures().times(5)).estimate().text();           // "5 calls · 902 remaining · fits 180 times"
steward.plan().add(new LastSeason().times(40)).estimate().text();       // "up to 40 calls · 652 remaining · fits 16 times"
steward.plan().add(new LiveMatch().every(Duration.ofSeconds(120)).over(Duration.ofHours(2)))
        .estimate().text();                                        // "about 132 calls · 902 remaining · fits 6 times"
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

#### Methods

| Method | What it gives |
|---|---|
| `affordable()` | whether all of it fits now, the next period's part and the optional part too |
| `text()` | its line: one job's, such as "about 132 calls · 902 remaining · fits 6 times", or several jobs' together, such as "309 calls · fits · 593 to spare" |
| `cost()` | what it costs now (all-or-nothing work at its most, step-by-step work at its likely cost) |
| `likely()`, `most()` | what it's likely to cost, and the most lately ([actual cost](/steward/usage/plan/actual-cost/)) |
| `upTo()` | whether its count is a most ("up to") |
| `howMany()` | how many times it fits in what's remaining (0: it doesn't) |
| `remaining()` | what's remaining to it now, at its priority |
| `afterTheReset()`, `optional()` | what it costs after the reset, and how much of it is optional |
| `ask()`, `why()`, `choices()` | whether to check with the person first, why, and their choices ([Asking First](/steward/usage/plan/plans/#asking-first)) |
| `useItOrLoseIt()` | lots is unused and the reset is near ([Spare Capacity](/steward/usage/spend/balance/#spare-capacity)) |
| `level(bands)` | how heavy one run is ([Usage Level](/steward/usage/spend/balance/#usage-level)) |
| `usage()` | the allowance now |

<div class="code-tabs-end"></div>

- **"About"** – the [actual cost](/steward/usage/plan/actual-cost/) of recent runs. **"Up to"** – a ranged action, at its most.
- **Fits N times** – how many more times it fits in what's remaining at its priority, also `estimate().howMany()`.
- **One job** – `steward.estimate(work)` is `steward.plan().add(work).estimate()`; `steward.estimate("scores-api", 12)` for a cost with no action behind it.
- **Doesn't fit** – it reads "1000 calls needed, 902 remaining until it resets", `affordable()` is `false` and `howMany()` 0.

#### A Day's Work

Add every job to the same plan to check they all fit together:

```java
steward.plan()
        .add(new Fixtures().times(5))
        .add(new LastSeason().times(40))
        .add(new LiveMatch().every(Duration.ofSeconds(120)).over(Duration.ofHours(2)))
        .add(new LiveMatch().every(Duration.ofSeconds(120)).over(Duration.ofHours(2)))
        .estimate().text();   // "309 calls · fits · 593 to spare"
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

Work that will run after the allowance starts again counts against the next period, not this one:

```java
steward.plan()
        .add(new Fixtures().times(5))
        .afterTheReset(new LastSeason().times(40))   // tonight's backfill, after midnight UTC
        .estimate().afterTheReset();            // 40: checked against tomorrow's 950
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

Every job in a plan must be on the same allowance; the same estimate says whether to [ask the person first](/steward/usage/plan/plans/#asking-first).

### Breakdown

`breakdown()` reads the plan piece by piece, in the order added, for a person who wants to see what makes up a cost:

```java
steward.plan()
        .add(fixtures)                                                               // calls: 3 listed, 2 due
        .add(new LiveMatch().every(Duration.ofSeconds(120)).over(Duration.ofHours(2)))   // a job
        .breakdown();
// fixtures     2 calls (2 due of 3)   1. Premier League · fixtures, 2. Championship · fixtures,
//                                     FA Cup · fixtures (not due: saved today)
// live-match   about 132 calls (60)   no calls listed: none are known in advance
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

- **[Calls](/steward/usage/plan/work/#calls)** – every call, the due ones numbered and the others with why not; after `all()`, all of them.
- **A job or an action** – its count and cost, with no calls.
- **After the reset** – its cost line says so: "40 calls after the reset".

Each piece is the same answer [calls](/steward/usage/plan/work/#calls) give on their own (`Calls.Answer`), so whatever shows one can show a
plan's. Like every read of a plan, it makes no calls and holds nothing.

An endpoint's calls read as its name and values ("ScoresApi.results(PL)") until you say how they should read, with
`@Describe` and a `CallNames` bean for the values' names:

```java
@Stale(on = GameFinished.class)
@Describe(what = "results", why = "scores for form and the model", group = "league")
Results results(@PathVariable String league, @RequestParam int page);

@Bean
CallNames names() { return (param, value) -> param.equals("league") ? leagues.name((String) value) : null; }   // null: as it is
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

Its calls then read "Premier League · results", grouped under Premier League, and one that isn't due says why:
"fetched 2 h ago", or "waiting for GameFinished". Without Spring Boot, `endpoints.useNames(names)`.

- **Your own reason** – `@Describe(notDue = "no game finished since the last refresh")` replaces Steward's.
- **Your own groups** – `CallNames.group(param, value)` names the group a value falls under, such as a team's next
  kick-off ("Playing Sat 20 Dec"); without it, the group is the value's name.

### Asking First

Before costly work, whether it should be confirmed first, why, and the choices, including something smaller if the
whole job won't fit: the same [estimate](/steward/usage/plan/plans/#estimate), read for the person.

```java
Estimate e = steward.estimate(new LiveMatch().every(Duration.ofSeconds(120)).over(Duration.ofHours(2)));
e.ask();       // true
e.why();       // "about 132 calls is 15% of the 902 remaining"
e.choices();   // "about 132 calls · 902 remaining"
               // "Not now: starts again at 00:00 UTC"
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

It asks when:

- **It doesn't fit** – at the work's priority.
- **It crosses a line** – it would spend the reserve, or take what's remaining below where optional work stops.
- **It costs a lot** – more than 10% of what's remaining (the allowance's [`ask-above`](/steward/configuration/allowances/); 0 asks every time).

Otherwise `ask()` is false, and the one choice is all of it. The choices:

- **`ALL`** – when it fits: "about 132 calls · 902 remaining".
- **`WHAT_FITS`** – when an "up to" or step-by-step job doesn't fit whole: "20 of the 40 · 20 calls". For several jobs,
  their parts in order (optional ones last), cutting down the one that can be: "902 calls · squads 302 of the 500".
- **`IMPORTANT_ONLY`** – when several jobs don't fit, but do without their optional work: "Only the important parts:
  137 calls".
- **`NOT_NOW`** – always: "Not now: starts again at 00:00 UTC".

Each choice has its `units()` (or several jobs' `parts()`) to run, and whether it's `affordable()`. Asking holds nothing: whatever is picked is
checked again when it runs, so if other work spent the calls meanwhile, the run is refused with its reason.

In a web app, that's two requests: one for the choices, one to run the one picked.

```java
@GetMapping("/api/matches/{id}/follow/estimate")       // the pop-up: why, and the choices
Estimate estimate(@PathVariable long id) {
    return steward.estimate(new LiveMatch().every(Duration.ofSeconds(seconds)).over(Duration.ofHours(2)));
}

@PostMapping("/api/matches/{id}/follow")               // the person chose: run it
Match follow(@PathVariable long id, @RequestParam long count) {
    return steward.run(new LiveMatch().times(count), () -> followMatch(id, count)).result();
}
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

### Run

A plan of [endpoint](/steward/configuration/endpoints/) calls can make them itself: `endpoints.calls(...)` is work a plan takes, every call listed, the due ones counted.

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

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

`run()` makes all of them or none, unless every endpoint is `@StepByStep`, which stops where the allowance can't take
the next call and says why.

Steward warns about calls through the group's client that aren't any of its interface's methods, and about a call
made again and again while it's fresh: "ScoresApi.fixtures(PL) called 12 times today while fresh: read it from where
it's saved".

<div class="tabs-end"></div>

For a single cost with no action, `steward.estimate(resource, cost)` takes an allowance's name and a plain cost instead:
`steward.estimate("scores-api", 12).text()` gives "12 calls · 902 remaining".
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/plan/">&larr; Plan</a>
<a href="/steward/usage/plan/work/">Work &rarr;</a>
</nav>
