---
title: 'Each Call''s Values'
permalink: /steward/usage/plan/each-calls-values/
nav_order: 3
parent: 'Plan'
grand_parent: 'Usage'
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

`@Cost` takes any rule your API has, in one of three forms:

| Form | When | Example |
|---|---|---|
| a number | every call costs the same | `@Cost("2")`{:.language-java .highlight} |
| an expression over the call's arguments | the cost follows what's sent, such as 1 per item in a list | `@Cost("#markets.size() * #regions.size()")`{:.language-java .highlight} |
| a method of your own bean | any other rule, such as one item priced higher than the rest | `@Cost("@oddsPricing.cost(#markets, #regions)")`{:.language-java .highlight} |

`#name` is one of the call's parameters, and `@name` one of your beans. An expression counts what's in the arguments,
so where a setting adds several items (a checkbox that sends three markets), put them all in the list it gives; where
one item costs more than one, use your own bean:

```java
@Component
class OddsPricing {
    private static final Map<String, Long> PRICE = Map.of("player_props", 5L);   // the rest: 1

    long cost(List<String> markets, List<String> regions) {
        long perRegion = markets.stream().mapToLong(m -> PRICE.getOrDefault(m, 1L)).sum();
        return perRegion * regions.size();
    }
}
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

In Spring Boot, `@name` is any bean. Without Spring Boot, give `Endpoints` the objects the expressions name:

```java
Endpoints endpoints = new Endpoints(steward, Map.of("settings", settings, "fixtureRepository", fixtureRepository));
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/plan/work/">&larr; Work</a>
<a href="/steward/usage/plan/actual-cost/">Actual Cost &rarr;</a>
</nav>
