---
title: 'Reading'
permalink: /steward/endpoints/reading/
nav_order: 4
parent: 'Endpoints'
grand_parent: 'Steward'
---

# Reading

{% raw %}
`endpoints.read(...)` fetches first only when the call is due and affordable, then runs your reader:

```java
List<Fixture> pl = endpoints.read(ScoresApi::fixtures, "PL", () -> fixtures.findByLeague("PL"));

Endpoints.Read<List<Fixture>> r = endpoints.readWithInfo(ScoresApi::fixtures, "PL", () -> fixtures.findByLeague("PL"));
r.age();       // 2h: "updated 2 hours ago"
r.fetched();   // whether it called the API just now
r.stale();     // older than fresh-for, because the allowance was low
```

| To | Write |
|---|---|
| fetch whatever its age (a Refresh button) | `Endpoints.refetch(() -> …)` |
| never fetch (offline, or saving calls) | `Endpoints.savedOnly(() -> …)` |
| make it due now (you know it changed) | `endpoints.evict(ScoresApi::fixtures, "PL")` |
| a different freshness this time (match day) | `endpoints.read(ScoresApi::fixtures, "PL", Duration.ofMinutes(10), reader)` |

When only the reserve is left, a due read uses what's saved, up to `stale-if-low` old, rather than refusing.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/endpoints/keeping-the-data/">&larr; Keeping The Data</a>
<a href="/steward/endpoints/plans-from-endpoints/">Plans From Endpoints &rarr;</a>
</nav>
