---
title: 'Runs'
permalink: /steward/using-steward/runs/
nav_order: 7
parent: 'Using Steward'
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
