---
title: 'Spare capacity'
permalink: /steward/using-steward/spare-capacity/
nav_order: 9
parent: 'Using Steward'
grand_parent: 'Steward'
---

# Spare capacity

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
