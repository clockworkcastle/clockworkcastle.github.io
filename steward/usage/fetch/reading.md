---
title: 'Reading'
permalink: /steward/usage/fetch/reading/
nav_order: 3
parent: 'Fetch'
grand_parent: 'Usage'
---

# Reading

{% raw %}
`endpoints.call(...).read(...)` fetches first only when the call is due and affordable, then runs your reader:

```java
List<Fixture> pl = endpoints.call(ScoresApi::fixtures, "PL").read(() -> fixtures.findByLeague("PL"));

StewardEndpoints.Read<List<Fixture>> r = endpoints.call(ScoresApi::fixtures, "PL").readWithInfo(() -> fixtures.findByLeague("PL"));
r.age();       // 2h: "updated 2 hours ago"
r.fetched();   // whether it called the API just now
r.stale();     // older than its @Stale(after), because the allowance was low
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

| To | Write |
|---|---|
| fetch it only if it's due, with no reader | `endpoints.call(ScoresApi::squad, 64).fetchIfDue()` (true if it fetched) |
| ask whether it's due, and why | `endpoints.call(ScoresApi::squad, 65).due()` ("due: never fetched") |
| note a fetch your app made before Steward | `endpoints.call(ScoresApi::fixtures, "PL").fetchedBefore(at)` (only if Steward has none) |
| fetch whatever its age (a Refresh button) | `StewardEndpoints.refetch(() -> …)` |
| never fetch (offline, or saving calls) | `StewardEndpoints.savedOnly(() -> …)` |
| make it due now (you know it changed) | `endpoints.call(ScoresApi::fixtures, "PL").evict()` |
| stale sooner this time (match day) | `endpoints.call(ScoresApi::fixtures, "PL").read(Duration.ofMinutes(10), reader)` |

When only the reserve is left, a due read uses what's saved, up to `stale-if-low` old, rather than refusing.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/fetch/keeping-the-data/">&larr; Keeping The Data</a>
<a href="/steward/usage/fetch/searches/">Searches &rarr;</a>
</nav>
