---
title: 'External APIs'
permalink: /steward/set-up/external-apis/
nav_order: 1
parent: 'Set Up'
grand_parent: 'Steward'
has_children: true
has_toc: false
---

# External APIs

{% raw %}
An external API is one your app calls, such as the Football Scores API: not one your app serves. Define its endpoints
once, as a Spring HTTP service interface, and Steward knows every call your app can make to it: it checks and counts each one, knows which are due, saves the responses with your code, works out what
they cost, and makes [plans](/steward/endpoints/plans-from-endpoints/) from them, with no costs or counts to write down
([Endpoints](/steward/endpoints/)).

Can't describe it as an interface, such as a vendor's SDK? See [Other Clients](/steward/set-up/external-apis/other-clients/): its calls are checked
and counted, but nothing more.

### Define The API's Endpoints

The external API's endpoints you use, one method each, with Spring's own annotations: their paths and parameters,
nothing from your app.

```java
@HttpExchange
public interface ScoresApi {

    @GetExchange("/fixtures/{league}")
    List<Fixture> fixtures(@PathVariable String league);

    @GetExchange("/results/{league}")
    Results results(@PathVariable String league, @RequestParam int page);

    @GetExchange("/teams/{id}/squad")
    Squad squad(@PathVariable long id);

    @GetExchange("/odds/{event}")
    EventOdds odds(@PathVariable String event, @RequestParam List<String> markets, @RequestParam List<String> regions);

    @GetExchange("/matches/{id}/live")
    Live live(@PathVariable long id);

    @GetExchange("/matches/{id}/stats")
    Stats stats(@PathVariable long id);

    @GetExchange("/matches/{id}/events/{n}")
    MatchEvent event(@PathVariable long id, @PathVariable int n);
}
```

That's enough for every call to be checked and counted. To also fetch only what's due, save responses with your own
code and plan, add Steward's annotations later ([Endpoints](/steward/endpoints/)).

### Register It

<div class="tabs-begin"></div>

##### In Spring Boot

Two parts, both needed. First, put the interface in an HTTP service group named like its
[allowance](/steward/set-up/allowances/) (the next step):

```java
@Configuration(proxyBeanMethods = false)
@ImportHttpServices(group = "scores-api", types = ScoresApi.class)
class ApiConfig { }
```

Then give the group the API's address:

```yaml
spring:
  http:
    serviceclient:
      scores-api:
        base-url: https://api.football-scores.example
```

Ask for the `ScoresApi` bean wherever you need it.

##### Without Spring Boot

Build the client with Spring's `HttpServiceProxyFactory`, and give it to `register`:

```java
RestClient client = RestClient.builder()
        .baseUrl("https://api.football-scores.example")
        .requestInterceptor(new AllowanceInterceptor(steward, "scores-api", 1))
        .build();
ScoresApi raw = HttpServiceProxyFactory.builderFor(RestClientAdapter.create(client)).build()
        .createClient(ScoresApi.class);

Endpoints endpoints = new Endpoints(steward, Map.of());                  // steward: see Allowances
ScoresApi scoresApi = endpoints.register(ScoresApi.class, raw, "scores-api");   // use this one, not raw
```

The app needs Spring's `spring-web`, `spring-expression` and `spring-tx` jars: the libraries, not a Spring app.

<div class="tabs-end"></div>

### Call It

Call it like any other client. Every call is checked before it's sent and counted after:

```java
List<Fixture> fixtures = scoresApi.fixtures("PL");
Results results = scoresApi.results("PL", 1);
Squad squad = scoresApi.squad(57);
EventOdds odds = scoresApi.odds("ev-123", List.of("h2h"), List.of("uk"));
Live live = scoresApi.live(9001);
Stats stats = scoresApi.stats(9001);
MatchEvent event = scoresApi.event(9001, 3);
```

A call that would go over the allowance isn't sent ([Exception Handling](/steward/usage/exception-handling/)). To fetch only what's
due and plan a day's calls, see [Endpoints](/steward/endpoints/). Most APIs need a key: [API Keys](/steward/set-up/external-apis/api-keys/).
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/set-up/">&larr; Set Up</a>
<a href="/steward/set-up/external-apis/api-keys/">API Keys &rarr;</a>
</nav>
