---
title: 'Work'
permalink: /steward/usage/plan/work/
nav_order: 2
parent: 'Plan'
grand_parent: 'Usage'
---

# Work

{% raw %}
What goes into a [plan](/steward/usage/plan/plans/): an action you declare, run as a job, or the calls your app lists for one.

### Actions

Name each kind of work once, and Steward can price it, check it and learn what it really costs. Most work is more than
one call: a batch across several items, or a job that keeps calling for an hour or two. Things your app only notices,
such as a game finishing, are actions too: they cost nothing, but they can make saved data out of date.

A class of its own, usually a record whose fields say what it's about. One that spends calls says which allowance and
what one costs; one that costs nothing needs nothing more.

<div class="code-tabs-begin"></div>

```java
@Spends("scores-api") @Cost(1)                                           // 1 per competition
public record Fixtures() implements StewardAction {}

@Spends("scores-api") @Cost(1) @AtMost                                     // 1 per page, up to that many
@RunsAt(OPTIONAL)
public record LastSeason() implements StewardAction {}

@Spends("scores-api") @Cost(2) @StepByStep @Held                     // 2 per refresh: /live, /stats
public record LiveMatch() implements StewardAction {}

@Spends("scores-api") @Cost(2)
public record LiveRefresh(long game, String league) implements StewardAction {}

public record GameFinished(String league, long game, List<Long> team) implements StewardAction {}   // costs nothing
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

##### Annotations

| Annotation | What it sets | Required | Default |
|---|---|---|---|
| `@Spends("scores-api")`{:.language-java .highlight} | which allowance it spends: without it, it costs nothing | for one that spends | costs nothing |
| `@Cost(2)`{:.language-java .highlight} | your estimated cost of one; runs then learn the [actual cost](/steward/usage/plan/actual-cost/). Or `@CostEach`{:.language-java .highlight} on a field, or your own `cost()` | no | 1 |
| `@RunsAt(OPTIONAL)`{:.language-java .highlight} | the [priority](/steward/usage/spend/priorities/) it runs at (`OPTIONAL` by static import from `Priority`) | no | `NORMAL` |
| `@StepByStep`{:.language-java .highlight} | each call checked; it stops when the next won't fit | no | all-or-nothing |
| `@AtMost`{:.language-java .highlight} | its units are a most, not an exact count ("up to 40 calls") | no | exact |
| `@Held`{:.language-java .highlight} | [holds its likely cost](/steward/usage/plan/actual-cost/#runs) while it runs, so other work can't take it | no | holds nothing |

<div class="code-tabs-end"></div>

Its name is the class's in kebab case (`live-refresh`), shown in estimates, breakdowns and the
[web API](/steward/usage/web-api/). On a class, `@Spends` takes only the allowance: a cost there stops the start ("Fixtures: @Spends
cost is for methods; use @Cost").

- **Once** – an action on its own is work: `plan.add(new Fixtures())`.
- **Units** – `steward.run(new LastSeason().times(6), work)` runs it for 6 units; `times(6, settings)` keeps its
  learnt cost apart for those settings. The web API takes `?units=6` for it too.
- **Repeated** – `new LiveMatch().every(Duration.ofSeconds(120)).over(Duration.ofHours(2))` is 60 refreshes.
- **A cost of its own** – one that depends on its fields: `@CostEach` on a field (`@CostEach List<String> markets`),
  or a `cost()` method (`return commentary ? 3 : 2;`).
- **A calls list** – `Calls.of(LastSeason.class, () -> ...)` lists the calls it would make.
- **What it's likely to cost** – `steward.estimate(new LiveRefresh(42, "PL").times(1, settings)).likely()`, and
  `most()` for the highest lately.

What Steward knows about an action (its allowance, name, cost of one, priority, "up to") is an `ActionInfo`, which it
hands out to read (`job.action()`, `calls.action()`); your app declares actions as classes, never as one of these.

You choose what one is: an item, a page, a refresh. Without step by step, an action is all-or-nothing: refused before
it starts unless its most fits. Either way, say how many times as a [job](/steward/usage/plan/work/#jobs) wherever that work comes up:
[Plans](/steward/usage/plan/plans/), [Asking First](/steward/usage/plan/plans/#asking-first), [Runs](/steward/usage/plan/actual-cost/#runs) (which learn the [actual cost](/steward/usage/plan/actual-cost/)),
[Usage Level](/steward/usage/spend/balance/#usage-level) and [Calls](/steward/usage/plan/work/#calls). The calls inside are counted either way.

#### Run Or Publish

An action class that spends calls is run: Steward checks it fits, runs your code, and counts its calls. One that costs
nothing is published, when your app notices it. Either way, once it has happened, endpoints that are
[stale on](/steward/usage/fetch/when-its-due/) it go stale:

```java
steward.run(new LiveRefresh(42, "PL"), () -> scores.live(42));        // checked, run, counted; then it has happened
steward.publish(new GameFinished("PL", 5512, List.of(64L, 65L)));     // free: it happened
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

In Spring Boot, publishing it as a Spring event does the same: `publisher.publishEvent(new GameFinished(...))`. A run
that's refused or stops early hasn't happened.

#### What It Sets Off

A plan of an action counts its own cost and the calls it [fetches straight away](/steward/usage/fetch/when-its-due/), so the estimate is
what it will really spend, and even a free action has one when it sets fetches off:

```java
steward.plan().add(new LiveRefresh(42, "PL")).estimate();                      // 2, and stats(42) fetched now: 3 calls
steward.plan().add(new GameFinished("PL", 5512, List.of(64L))).estimate();    // only what it fetches now: 1 call
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

Calls that only go stale add nothing until they're fetched.

#### Jobs

The action is what one costs; the job is how many. Say it the way you know it:

| You know | Write | Such as |
|---|---|---|
| the exact calls | [`Calls`](/steward/usage/plan/work/#calls) | the competitions due for a refresh: Steward counts them |
| just how many | `.times(count)` | 5 pages of last season |
| how often, for how long | `.every(frequency).over(span)` | a live match: nobody knows its calls in advance |


```java
int count = 5;                                                  // how many this time: 5 competitions
new Fixtures().times(count);

int seconds = 120;                                              // refresh every 120 s
new LiveMatch().every(Duration.ofSeconds(seconds)).over(Duration.ofHours(2));   // for 2 hours: 60 refreshes
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

- **Once** – an action on its own counts as one: `.add(new Fixtures())`.
- **Repeated work** – `every(...).over(...)` works out the count (rounded down, at least 1), and its
  [actual cost](/steward/usage/plan/actual-cost/) is learnt separately for each frequency.
- **A setting that changes how many** – work out the count in your app and pass it to `times(count)`.
- **A setting that changes what one costs** – declare another action, such as one with full detail and one without, and
  pick the one the setting asks for.

### Calls

An action's calls this time: your app lists the calls its work will make, in order, each due or not, built from its own
data and settings each time it's asked. Steward counts them, so a [plan](/steward/usage/plan/plans/) needs no `times(...)`, and answers what
a person sees: the action's priority, the unit, how many are due, their order and what the due ones cost.

```java
Calls squads = Calls.of(SQUADS, () -> teams.playingSoon().stream()
        .map(t -> new Calls.Entry(t.name() + " · squad", "players and their season stats", t.nextGameDay(),
                t.squadIsOld(), t.squadIsOld() ? null : "saved after their last game"))
        .toList());

steward.plan().add(squads).estimate().text();          // the due ones: "up to 2 calls · 902 remaining · fits 451 times"
steward.plan().add(squads).all().estimate().text();    // every one, as if nothing were saved: "up to 3 calls · …"

Calls.Answer a = squads.answer(steward);       // the same as a plan's breakdown() gives for it
a.priority();   // NORMAL
a.due();        // 2 (of a.total(): 3)
a.cost();       // "up to 2 calls"
a.calls();      // Brentford · squad (not due: saved after their last game), 1. Peterborough · squad, 2. Oxford · squad
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

- **Due or all** – a plan counts the due calls (what running it now costs); `all()` counts every one listed (what it
  costs from fresh, for a settings page). Jobs from `times` and `every`/`over` count the same either way.
- **In order** – list the calls in the order your work makes them. The due ones are numbered from 1 in that order,
  which is the order What Fits cuts them in.
- **Due or not** – a call that isn't due (what's saved is still current) is listed but not counted; say why with its
  last argument, or leave it null.
- **Nothing spent** – counting and answering make no calls and hold nothing. Build the list from what's saved, never
  by calling the API.

Declared as a Spring bean, its calls are also on the [Actuator Endpoint](/steward/monitoring/#actuator-endpoint) at
`/actuator/steward/{resource}/{action}`.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/plan/plans/">&larr; Plans</a>
<a href="/steward/usage/plan/each-calls-values/">Each Call's Values &rarr;</a>
</nav>
