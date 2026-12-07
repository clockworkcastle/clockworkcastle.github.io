---
title: 'Endpoints'
permalink: /steward/endpoints/
nav_order: 4
parent: 'Steward'
has_children: true
---

# Endpoints

{% raw %}
Describe an API once, as a Spring HTTP service interface, and Steward knows every call your app can make: which are
due, what they'll cost and whether they fit. Estimates then need no counts or costs from you, and "fetched" and
"saved" stay in step, wherever you keep the data.

```java
@HttpExchange
public interface ScoresApi {

    @GetExchange("/fixtures/{league}")
    @ForEach(param = "league", values = "@settings.leagues()")           // one call per ticked league
    @SaveWith("@fixtures.saveAll(#response)")                           // where the response goes
    List<Fixture> fixtures(@PathVariable String league);
}
```

```java
@Configuration(proxyBeanMethods = false)
@ImportHttpServices(group = "scores-api", types = ScoresApi.class)     // the group's name is the allowance's
class ApiConfig { }
```

```yaml
steward:
  allowances:
    scores-api:
      fetch:
        - path: /fixtures/**
          fresh-for: 6h
```

Your code calls `scoresApi.fixtures("PL")` as usual: Steward checks and counts it, hands the response to the saver,
and notes when it was fetched. The `Endpoints` bean then reads, and plans take its calls:

```java
endpoints.read(ScoresApi::fixtures, "PL", () -> fixtures.findByLeague("PL"));   // fetches first only if due
steward.plan().add(endpoints.calls(ScoresApi::fixtures)).estimate();           // "2 calls · 902 remaining · fits 451 times"
```

Endpoints need Spring's `spring-web`, `spring-expression` and `spring-tx` jars. In Spring Boot they set themselves up;
in any other Java app, build the client with `HttpServiceProxyFactory` and hand it over:
`ScoresApi api = endpoints.register(ScoresApi.class, client, "scores-api")`, with
`new Endpoints(steward, Map.of("settings", settings, "fixtures", repository))` for the beans its expressions name.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/usage-level/">&larr; Usage Level</a>
<a href="/steward/endpoints/each-calls-values/">Each Call's Values &rarr;</a>
</nav>
