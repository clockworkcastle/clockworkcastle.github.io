---
title: 'Caching'
permalink: /steward/usage/caching/
nav_order: 10
parent: 'Usage'
grand_parent: 'Steward'
---

# Caching

{% raw %}
The cheapest call is the one you don't make. Your cache sits in front of Steward: a call it serves never reaches
Steward or the API, so it costs nothing.

```mermaid
flowchart LR
    A[Your code] --> C{"In your cache?"}
    C -->|yes| R[The saved response: no call]
    C -->|no| S{"Steward: enough left?"}
    S -->|yes| API[The API: counted] --> K[Saved in the cache]
    S -->|no| X[Refused, with the reason]
```

Where to keep what you fetch is your app's choice; Steward works with any of these:

| | Survives a restart | In the example |
|---|---|---|
| Spring's `@Cacheable`, in memory | No | this week's fixtures, for an hour |
| `@Cacheable` with Redis ([Spring Boot's caching docs](https://docs.spring.io/spring-boot/reference/io/caching.html)) | Yes | the same, shared by several copies of the app |
| Your own database tables | Yes | past seasons' results: they never change |

With `@Cacheable` (and `@EnableCaching` once), a repeated call with the same arguments gets the saved response:

```java
@Cacheable("fixtures")
public Fixtures fixtures(String league) {
    return scores.get().uri("/fixtures/{league}", league).retrieve().body(Fixtures.class);   // counted by Steward
}
```

For data that never changes, keep it in your own table and only fetch what isn't there:

```java
public List<Result> results(String league, String season) {
    List<Result> saved = repo.results(league, season);
    if (!saved.isEmpty()) {
        return saved;                                                  // a past season never changes: no call
    }
    List<Result> fetched = Steward.at(Priority.OPTIONAL, () -> fetchAllPages(league, season));   // GET /results...
    repo.save(league, season, fetched);
    return fetched;
}
```
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/spare-capacity/">&larr; Spare Capacity</a>
<a href="/steward/usage/usage-level/">Usage Level &rarr;</a>
</nav>
