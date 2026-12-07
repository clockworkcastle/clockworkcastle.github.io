---
title: 'Calls'
permalink: /steward/usage/calls/
nav_order: 4
parent: 'Usage'
grand_parent: 'Steward'
---

# Calls

{% raw %}
An action's calls this time: your app lists the calls its work will make, in order, each due or not, built from its own
data and settings each time it's asked. Steward counts them, so a [plan](/steward/usage/plans/) needs no `times(...)`, and answers what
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
<a href="/steward/usage/balance/">&larr; Balance</a>
<a href="/steward/usage/confirmation/">Confirmation &rarr;</a>
</nav>
