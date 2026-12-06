---
title: 'Spare Capacity'
permalink: /steward/usage/spare-capacity/
nav_order: 9
parent: 'Usage'
grand_parent: 'Steward'
---

# Spare Capacity

{% raw %}
Background work that only needs to run when the calls are there (refreshing data nobody asked for yet, backfilling)
can ask whether now is a good time:

```java
Steward.Affordable a = steward.affordable("scores-api", 40, Priority.OPTIONAL);
if (a.yes()) loadLastSeason("PL");                // plenty left: go ahead
if (a.useItOrLoseIt()) refreshSquads();           // lots unused, and the reset is near
```

- **`yes()`** – there's plenty left at that priority.
- **`useItOrLoseIt()`** – lots is unused and the reset is near: it would go to waste anyway.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/learnt-costs/">&larr; Learnt Costs</a>
<a href="/steward/usage/caching/">Caching &rarr;</a>
</nav>
