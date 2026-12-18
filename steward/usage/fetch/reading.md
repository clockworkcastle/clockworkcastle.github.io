---
title: 'Reading'
permalink: /steward/usage/fetch/reading/
nav_order: 3
parent: 'Fetch'
grand_parent: 'Usage'
---

# Reading

{% raw %}
`endpoints.read(...)` fetches first only when the call is due and affordable, then runs your reader:

```java
List<Fixture> pl = endpoints.read(ScoresApi::fixtures, "PL", () -> fixtures.findByLeague("PL"));

StewardEndpoints.Read<List<Fixture>> r = endpoints.readWithInfo(ScoresApi::fixtures, "PL", () -> fixtures.findByLeague("PL"));
r.age();       // 2h: "updated 2 hours ago"
r.fetched();   // whether it called the API just now
r.stale();     // older than its @StaleAfter, because the allowance was low
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

| To | Write |
|---|---|
| fetch whatever its age (a Refresh button) | `StewardEndpoints.refetch(() -> …)` |
| never fetch (offline, or saving calls) | `StewardEndpoints.savedOnly(() -> …)` |
| make it due now (you know it changed) | `endpoints.evict(ScoresApi::fixtures, "PL")` |
| stale sooner this time (match day) | `endpoints.read(ScoresApi::fixtures, "PL", Duration.ofMinutes(10), reader)` |

When only the reserve is left, a due read uses what's saved, up to `stale-if-low` old, rather than refusing.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/fetch/keeping-the-data/">&larr; Keeping The Data</a>
<a href="/steward/usage/fetch/searches/">Searches &rarr;</a>
</nav>
