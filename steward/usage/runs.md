---
title: 'Runs'
permalink: /steward/usage/runs/
nav_order: 7
parent: 'Usage'
grand_parent: 'Steward'
---

# Runs

{% raw %}
Run work through Steward, so every call inside counts towards it and its real cost is learnt.

```java
Steward.Ran<Match> ran = steward.run(LIVE_MATCH, refreshes, settings, () -> followMatch(id));
ran.spent();     // 129
ran.stopped();   // null, or "Stopped: 1 call needed, 0 left (50 kept spare) until it resets"
```

- **All-or-nothing** – refused before it starts unless its most fits.
- **Step-by-step** – stops part way when the next call won't fit, and `stopped()` says why.

Only runs that finish are learnt from.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/what-work-calls/">&larr; What Work Calls</a>
<a href="/steward/usage/learnt-costs/">Learnt Costs &rarr;</a>
</nav>
