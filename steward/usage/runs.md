---
title: 'Runs'
permalink: /steward/usage/runs/
nav_order: 10
parent: 'Usage'
grand_parent: 'Steward'
---

# Runs

{% raw %}
Run work through Steward, so every call inside counts towards it and its actual cost is learnt.

```java
Job match = LIVE_MATCH.every(Duration.ofSeconds(120)).over(Duration.ofHours(2));   // a 2-hour match, 60 refreshes
Steward.Ran<Match> ran = steward.run(match, () -> followMatch(id));
ran.spent();     // 129
ran.stopped();   // null, or "Stopped: 1 call needed, 0 remaining (50 kept spare) until it resets"
```

- **All-or-nothing** – refused before it starts unless its most fits.
- **Step-by-step** – stops part way when the next call won't fit, and `stopped()` says why.

Only runs that finish are learnt from.

Work that mustn't stop half way can hold its likely cost while it runs, so other work can't take it:

```java
static final Action LIVE_MATCH = Action.of("scores-api", "live match", Cost.each(2)).stepByStep().reserved();

steward.run(match, () -> followMatch(id));   // holds about 132 calls; what's unspent is released at the end
```
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/priorities/">&larr; Priorities</a>
<a href="/steward/usage/spare-capacity/">Spare Capacity &rarr;</a>
</nav>
