---
title: 'Priorities'
permalink: /steward/priorities/
nav_order: 5
parent: 'Steward'
---

# Priorities

{% raw %}
| Priority | Goes while | Trains example |
|---|---|---|
| `ESSENTIAL` | anything's left, the reserve too | departures from the station you're standing at |
| `NORMAL` (default) | more than the reserve is left | looking up a route |
| `OPTIONAL` | more than 30% is left | refreshing timetables overnight |

```java
Steward.at(Priority.ESSENTIAL, () -> trains.get().uri("/departures/{s}", here).retrieve().body(Board.class));
Steward.at(Priority.OPTIONAL, () -> refreshTimetables());
```

Every guarded call inside counts at that priority.
{% endraw %}
