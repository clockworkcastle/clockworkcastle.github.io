---
title: 'Keeping The Data'
permalink: /steward/endpoints/keeping-the-data/
nav_order: 3
parent: 'Endpoints'
grand_parent: 'Steward'
---

# Keeping The Data

{% raw %}
Steward never keeps or maps your data: `@SaveWith` hands each response to your own code (here
`@fixtureRepository`, your app's repository), then notes the fetch, in one
short transaction after the call. A save that fails notes nothing, so the call stays due. Keep it however suits you:

<div class="tabs-begin"></div>

### Table Rows

Spring Data JDBC maps it to your table, so you can query it:

```java
@Table("fixture")
public record Fixture(@Id long id, String league, String home, String away, Instant kickoff) { }

public interface FixtureRepository extends ListCrudRepository<Fixture, Long> {
    List<Fixture> findByLeague(String league);
}

@SaveWith("@fixtureRepository.saveAll(#response)")
```

### In-Memory Cache

Spring's cache (Caffeine, say), with `has` so a restart that empties it makes the calls due again:

```java
@SaveWith(value = "@fixtureCache.put(#league, #response)", has = "@fixtureCache.has(#league)")
```

### Anything Else

A file, Redis, another service: any bean method that takes the response.

```java
@SaveWith("@fixtureFiles.write(#league, #response)")
```

<div class="tabs-end"></div>

Steward's note of what was fetched and your data should last as long as each other: data in tables with
`steward.store: database`, data in memory with `steward.store: memory`, or a `has` check.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/endpoints/when-its-due/">&larr; When It's Due</a>
<a href="/steward/endpoints/reading/">Reading &rarr;</a>
</nav>
