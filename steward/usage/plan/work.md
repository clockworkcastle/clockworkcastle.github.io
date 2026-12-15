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

Name each kind of work once, with your estimate of what one costs, and Steward can price it, check it and learn what it
really costs. Most work is more than one call: a batch across several items, or a job that keeps calling for an hour or two.

<div class="code-tabs-begin"></div>

```java
static final Action FIXTURES    = Action.of("scores-api", "fixtures", Cost.each(1));    // 1 per competition
static final Action LAST_SEASON = Action.of("scores-api", "last season", Cost.each(1))  // 1 per page of results
        .ranged().at(Priority.OPTIONAL);                                               // up to that many
static final Action LIVE_MATCH  = Action.of("scores-api", "live match", Cost.each(2))   // 2 per refresh: /live, /stats
        .stepByStep();
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

#### Arguments

In the order `Action.of(...)` takes them:

| # | Argument | What it sets | Required |
|---|---|---|---|
| 1 | `resource` | which allowance it spends (such as `"scores-api"`) | yes |
| 2 | `name` | its name, shown in estimates, confirmations and breakdowns (such as `"live match"`) | yes |
| 3 | `estimatedCost` | your estimated cost: `Cost.fixed(2)` (2 calls), `Cost.each(1)` (1 each), `Cost.each(1).plus(2)` (2 plus 1 each); runs then learn the [actual cost](/steward/usage/plan/actual-cost/) | yes |

#### Methods

| Method | What it sets | Required | Default |
|---|---|---|---|
| `.at(priority)` | the [priority](/steward/usage/spend/priorities/) it runs at | no | `Priority.NORMAL` |
| `.every(frequency).over(span)` | a job: repeated at this frequency for this long | no | once |
| `.ranged()` | the count is the most: "up to 40 calls" | no | exactly the count |
| `.reserved()` | [holds its likely cost](/steward/usage/plan/actual-cost/#runs) while it runs, so other work can't take it | no | holds nothing |
| `.stepByStep()` | each call checked; it stops when the next won't fit | no | all-or-nothing |
| `.times(count)` | a job: this many | no | once |

<div class="code-tabs-end"></div>

You choose what one is: an item, a page, a refresh. Without `.stepByStep()`, an action is all-or-nothing: refused
before it starts unless its most fits.

An action is a constant: declare it once, then say how many times as a [job](/steward/usage/plan/work/#jobs) wherever that work comes up:
[Plans](/steward/usage/plan/plans/), [Confirmation](/steward/usage/plan/plans/#confirmation), [Runs](/steward/usage/plan/actual-cost/#runs) (which learn the [actual cost](/steward/usage/plan/actual-cost/)),
[Usage Level](/steward/usage/spend/balance/#usage-level) and [Calls](/steward/usage/plan/work/#calls). The calls inside are counted either way.

#### Jobs

The action is what one costs; the job is how many. Say it the way you know it:

| You know | Write | Such as |
|---|---|---|
| the exact calls | [`Calls`](/steward/usage/plan/work/#calls) | the competitions due for a refresh: Steward counts them |
| just how many | `.times(count)` | 5 pages of last season |
| how often, for how long | `.every(frequency).over(span)` | a live match: nobody knows its calls in advance |


```java
int count = 5;                                                  // how many this time: 5 competitions
FIXTURES.times(count);

int seconds = 120;                                              // refresh every 120 s
LIVE_MATCH.every(Duration.ofSeconds(seconds)).over(Duration.ofHours(2));   // for 2 hours: 60 refreshes
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

- **Once** – an action on its own counts as one: `.add(DAILY_SYNC)`.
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
        .map(t -> new Calls.Call(t.name() + " · squad", "players and their season stats", t.nextGameDay(),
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
