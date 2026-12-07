---
title: 'API'
permalink: /steward/set-up/api/
nav_order: 2
parent: 'Set Up'
grand_parent: 'Steward'
---

# API

{% raw %}
Describe the API's calls once, as a Spring HTTP service interface, and Steward knows every call your app can make:
which are due, what they'll cost and whether they fit. No costs or counts to write down. (An app that calls the API
some other way connects its [client](/steward/set-up/clients/) instead.)

```java
@HttpExchange
public interface ScoresApi {

    @GetExchange("/fixtures/{league}")
    @ForEach(param = "league", values = "@settings.leagues()")           // one call per ticked league
    @SaveWith("@fixtureRepository.saveAll(#response)")                  // where the response goes
    List<Fixture> fixtures(@PathVariable String league);

    @GetExchange("/teams/{id}/squad")
    @ForEach(param = "id", values = "@settings.teamIds()")
    @SaveWith("@squadSaver.save(#id, #response)")
    Squad squad(@PathVariable long id);
}
```

[Each call's values](/steward/endpoints/each-calls-values/), its cost and where its response goes are on its method; the
[annotations](/steward/endpoints/annotations/) are listed under Endpoints.

<div class="tabs-begin"></div>

### In Spring Boot

Register the interface in an HTTP service group named like its allowance, and say when its calls are due again:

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
steward:
  allowances:
    scores-api:
      fetch:
        - path: /fixtures/**
          fresh-for: 6h
        - path: /teams/*/squad
          fresh-for: 1d
```

Steward counts the group's calls for the allowance, and the `ScoresApi` bean your code is given is Steward's: its
calls are checked, counted, saved and noted. The `Endpoints` bean [reads](/steward/endpoints/reading/) and gives a
[plan](/steward/endpoints/plans-from-endpoints/) its calls.

### Without Spring Boot

Build the client with Spring's `HttpServiceProxyFactory`, connect Steward to it, and use the client `register` gives
back:

```java
RestClient client = RestClient.builder()
        .baseUrl("https://api.football-scores.example")
        .requestInterceptor(new AllowanceInterceptor(steward, "scores-api", 1))
        .build();
ScoresApi raw = HttpServiceProxyFactory.builderFor(RestClientAdapter.create(client)).build()
        .createClient(ScoresApi.class);

Endpoints endpoints = new Endpoints(steward, Map.of(                    // the beans its expressions name
        "settings", settings, "fixtureRepository", fixtures, "squadSaver", squads));
ScoresApi api = endpoints.register(ScoresApi.class, raw, "scores-api");
```

The allowance's class says when calls are due again (`freshFor()`), and the app needs Spring's `spring-web`,
`spring-expression` and `spring-tx` jars: the libraries, not a Spring app.

<div class="tabs-end"></div>

### API Keys

A key is never in a file, so add it to each request as it's sent, from wherever your app keeps it: a header, or a
query parameter.

```java
@Bean
RestClientHttpServiceGroupConfigurer scoresApiKey(SettingsService settings) {
    return groups -> groups.filterByName("scores-api").forEachClient((group, builder) ->
            builder.requestInterceptor((request, body, execution) -> {
                request.getHeaders().set("X-Api-Key", settings.apiKey("scores-api"));   // read on each call
                return execution.execute(request, body);
            }));
}
```

For a key in the query (`?apiKey=`), wrap the request with the key added to its URI:

```java
URI withKey = UriComponentsBuilder.fromUri(request.getURI())
        .queryParam("apiKey", settings.apiKey("odds-api")).build(true).toUri();
return execution.execute(new HttpRequestWrapper(request) {
    @Override public URI getURI() { return withKey; }
}, body);
```

The key isn't one of the interface's parameters, so it never reaches Steward's note of what was fetched; a parameter
named `key`, `apiKey`, `api_key` or `token` is left out of it anyway.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/set-up/allowances/usage-headers/">&larr; Usage Headers</a>
<a href="/steward/set-up/clients/">Clients &rarr;</a>
</nav>
