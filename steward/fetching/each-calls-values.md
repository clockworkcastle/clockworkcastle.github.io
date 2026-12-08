---
title: 'Each Call''s Values'
permalink: /steward/fetching/each-calls-values/
nav_order: 1
parent: 'Fetching'
grand_parent: 'Steward'
---

# Each Call's Values

{% raw %}
Where each parameter's values come from, as expressions over your own beans (here `@settings`, your app's settings),
read each time they're needed, so a changed setting changes the calls. Steward only calls them:

```java
@GetExchange("/teams/{id}/squad")
@ForEach(param = "id", values = "@settings.teamIds()",               // known once fixtures are saved
         atMost = "@settings.clubCount()", after = "fixtures")        // until then: up to every club
@StepByStep                                                           // a plan may make some, in order
Squad squad(@PathVariable long id);

@GetExchange("/results/{league}")
@ForEach(param = "league", values = "@settings.leagues()")
@Pages(param = "page", atMost = 5, until = "#response.page() >= #response.totalPages()")
@Importance(Priority.OPTIONAL)
Results results(@PathVariable String league, @RequestParam int page);

@GetExchange("/odds/{event}")
@With(param = "markets", value = "@settings.markets()")              // the same for every call
@With(param = "regions", value = "@settings.regions()")
@Cost("#markets.size() * #regions.size()")                           // known before the call
EventOdds odds(@PathVariable String event, @RequestParam List<String> markets, @RequestParam List<String> regions);
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

- **Not known yet** – with no values yet, `atMost` is counted, as "up to 92 calls"; a plan makes the `after` call
  first, then lists the real values.
- **Pages** – called until `until` says it was the last, or `atMost`; estimates count `atMost` until a call's page
  count is learnt.
- **Costs** – `@Cost` when you know it before the call; otherwise learnt from the API's headers (1 until then). The
  headers are read after every call either way, and Steward warns when they disagree with `@Cost`.

In Spring Boot, `@name` is any bean. Without Spring Boot, give `Endpoints` the objects the expressions name:

```java
Endpoints endpoints = new Endpoints(steward, Map.of("settings", settings, "fixtureRepository", fixtureRepository));
```
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/fetching/">&larr; Fetching</a>
<a href="/steward/fetching/when-its-due/">When It's Due &rarr;</a>
</nav>
