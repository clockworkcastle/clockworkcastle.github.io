---
title: 'Clients'
permalink: /steward/set-up/clients/
nav_order: 2
parent: 'Set Up'
grand_parent: 'Steward'
has_children: true
has_toc: false
---

# Clients

{% raw %}
Connect the API once, by describing its calls as a Spring HTTP service interface. Steward then knows every call your
app can make: it checks and counts each one, knows which are due, saves the responses with your code, works out what
they cost, and makes [plans](/steward/endpoints/plans-from-endpoints/) from them, with no costs or counts to write down
([Endpoints](/steward/endpoints/)).

Can't describe it as an interface, such as a vendor's SDK? See [Other Clients](/steward/set-up/clients/other-clients/): its calls are checked
and counted, but nothing more.

### Describe The API

One method per call, with where each call's values come from and where its response goes
([annotations](/steward/endpoints/annotations/)):

```java
@HttpExchange
public interface ScoresApi {

    @GetExchange("/fixtures/{league}")
    @ForEach(param = "league", values = "@settings.leagues()")           // one call per ticked league
    @SaveWith("@fixtureRepository.saveAll(#response)")                  // where the response goes
    List<Fixture> fixtures(@PathVariable String league);

    @GetExchange("/results/{league}")
    @ForEach(param = "league", values = "@settings.leagues()")
    @Pages(param = "page", atMost = 5, until = "#response.page() >= #response.totalPages()")
    @At(Priority.OPTIONAL)                                               // only while plenty is left
    @SaveWith("@resultRepository.saveAll(#response.results())")
    Results results(@PathVariable String league, @RequestParam int page);

    @GetExchange("/teams/{id}/squad")
    @ForEach(param = "id", values = "@settings.teamIds()",               // known once fixtures are saved
             atMost = "@settings.clubCount()", after = "fixtures")        // until then: up to every club
    @StepByStep                                                           // a plan may make some, in order
    @SaveWith("@squadSaver.save(#id, #response)")
    Squad squad(@PathVariable long id);

    @GetExchange("/odds/{event}")
    @ForEach(param = "event", values = "@fixtureRepository.upcomingIds()", after = "fixtures")
    @With(param = "markets", value = "@settings.markets()")              // the same for every call
    @With(param = "regions", value = "@settings.regions()")
    @Cost("#markets.size() * #regions.size()")                           // known before the call
    @SaveWith("@oddsRepository.save(#event, #response)")
    EventOdds odds(@PathVariable String event, @RequestParam List<String> markets, @RequestParam List<String> regions);

    // A live match: called directly while it's followed, as an action (Usage → Actions)
    @GetExchange("/matches/{id}/live")
    Live live(@PathVariable long id);

    @GetExchange("/matches/{id}/stats")
    Stats stats(@PathVariable long id);

    @GetExchange("/matches/{id}/events/{n}")
    MatchEvent event(@PathVariable long id, @PathVariable int n);
}
```

### Register It

<div class="tabs-begin"></div>

##### In Spring Boot

Put the interface in an HTTP service group named like its allowance, with the API's address:

```java
@Configuration(proxyBeanMethods = false)
@ImportHttpServices(group = "scores-api", types = ScoresApi.class)
class ApiConfig { }
```

```yaml
spring:
  http:
    serviceclient:
      scores-api:
        base-url: https://api.football-scores.example
```

Ask for the `ScoresApi` bean wherever you need it.

##### Without Spring Boot

Build the client with Spring's `HttpServiceProxyFactory`, and give it to `register`, with the beans its expressions
name:

```java
RestClient client = RestClient.builder()
        .baseUrl("https://api.football-scores.example")
        .requestInterceptor(new AllowanceInterceptor(steward, "scores-api", 1))
        .build();
ScoresApi raw = HttpServiceProxyFactory.builderFor(RestClientAdapter.create(client)).build()
        .createClient(ScoresApi.class);

Endpoints endpoints = new Endpoints(steward, Map.of(
        "settings", settings, "fixtureRepository", fixtures, "resultRepository", results,
        "squadSaver", squads, "oddsRepository", odds));
ScoresApi scoresApi = endpoints.register(ScoresApi.class, raw, "scores-api");   // use this one, not raw
```

The app needs Spring's `spring-web`, `spring-expression` and `spring-tx` jars: the libraries, not a Spring app.

<div class="tabs-end"></div>

### Use It

Call it like any other client:

```java
scoresApi.fixtures("PL");                                  // checked, sent, counted, saved
```

To fetch only what's due, [read](/steward/endpoints/reading/) through the `Endpoints` bean, or run a [plan](/steward/endpoints/plans-from-endpoints/) of its
calls. Most APIs need a key: [API Keys](/steward/set-up/clients/api-keys/).
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/set-up/allowances/usage-headers/">&larr; Usage Headers</a>
<a href="/steward/set-up/clients/api-keys/">API Keys &rarr;</a>
</nav>
