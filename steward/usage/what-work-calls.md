---
title: 'What Work Calls'
permalink: /steward/usage/what-work-calls/
nav_order: 12
parent: 'Usage'
grand_parent: 'Steward'
---

# What Work Calls

{% raw %}
When a person wants to see what makes up a cost ("42 calls per squads refresh"), list the calls your work would make.
Only your app knows them; Steward answers the rest: the action's priority, the unit, how many are due, their order and
what the due ones cost. Showing it is your app's job.

```java
Breakdown squads = Breakdown.of(SQUADS, () -> teams.playingSoon().stream()
        .map(t -> new Breakdown.Call(t.name() + " · squad", "players and their season stats", t.nextGameDay(),
                t.squadIsOld(), t.squadIsOld() ? null : "saved after their last game"))
        .toList());

Breakdown.Answer a = squads.answer(steward);
a.priority();   // NORMAL
a.due();        // 2 (of a.total(): 3)
a.cost();       // "up to 2 calls"
a.calls();      // Brentford · squad (not due: saved after their last game), 1. Peterborough · squad, 2. Oxford · squad
```

- **In order** – list the calls in the order your work makes them. The due ones are numbered from 1 in that order,
  which is the order What Fits cuts them in.
- **Due or not** – a call that isn't due (what's saved is still current) is listed but not counted; say why with its
  last argument, or leave it null.
- **Nothing spent** – answering makes no calls and holds nothing.

Declared as a Spring bean, a breakdown is also on the [Actuator Endpoint](/steward/monitoring/#actuator-endpoint) at
`/actuator/steward/{resource}/{action}`.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/usage-level/">&larr; Usage Level</a>
<a href="/steward/how-calls-are-counted/">How Calls Are Counted &rarr;</a>
</nav>
