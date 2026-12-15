---
title: 'Keeping The Data'
permalink: /steward/usage/fetch/keeping-the-data/
nav_order: 2
parent: 'Fetch'
grand_parent: 'Usage'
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

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

### In-Memory Cache

Spring's cache (Caffeine, say), with `has` so a restart that empties it makes the calls due again:

```java
@SaveWith(value = "@fixtureCache.put(#league, #response)", has = "@fixtureCache.has(#league)")
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

### Anything Else

A file, Redis, another service: any bean method that takes the response.

```java
@SaveWith("@fixtureFiles.write(#league, #response)")
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

<div class="tabs-end"></div>

Steward's note of what was fetched and your data should last as long as each other: data in tables with
`steward.store: database`, data in memory with `steward.store: memory`, or a `has` check.

### Endpoints Or Spring's Cache?

Spring's `@Cacheable` also reuses a copy until it expires, and with Steward counting its misses it's enough when you
only need "don't call this again for a while", an in-memory copy is fine, and the allowance is roomy. Endpoints add
what a cache can't know:

- **What's coming** – a cache only knows what it was asked for, and can't say how old it is. Steward knows every call
  your app will make (`@ForEach`) and when each was fetched, so a plan can say what tomorrow costs before it runs.
- **The allowance** – a cache refetches when an entry expires, however little is left. Steward checks first, and with
  only the reserve left it uses what's saved (`stale-if-low`).
- **Your own tables** – a cache holds each response as it came; with endpoints the data goes where you can query it,
  and survives a restart.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/fetch/when-its-due/">&larr; When It's Due</a>
<a href="/steward/usage/fetch/reading/">Reading &rarr;</a>
</nav>
