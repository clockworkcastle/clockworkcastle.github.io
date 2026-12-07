---
title: 'Clients'
permalink: /steward/set-up/clients/
nav_order: 2
parent: 'Set Up'
grand_parent: 'Steward'
---

# Clients

{% raw %}
Connect what makes the API's calls, once. Steward watches the calls **your app makes** (not calls coming in to it):
each is checked before it's sent, and counted after. Connect the HTTP client where you can: only the client sees each
response's usage headers. In Spring Boot, `steward` below is the bean the jar gives you: ask for it in a constructor.

<div class="tabs-begin"></div>

### HTTP Interface

The recommended way: describe the API's calls once, as a Spring HTTP service interface, and Steward knows every call
your app can make, which are due, what they'll cost and whether they fit, with no costs or counts to write down
([Endpoints](/steward/endpoints/)).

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

**In Spring Boot**, register the interface in an HTTP service group named like its allowance:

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

Steward counts the group's calls for the allowance, and the `ScoresApi` bean your code is given is Steward's: its
calls are checked, counted, saved and noted. The `Endpoints` bean [reads](/steward/endpoints/reading/) and gives a
[plan](/steward/endpoints/plans-from-endpoints/) its calls.

**Without Spring Boot**, build the client with Spring's `HttpServiceProxyFactory`, connect Steward to it, and use the
client `register` gives back:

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

The app needs Spring's `spring-web`, `spring-expression` and `spring-tx` jars: the libraries, not a Spring app.

### RestClient

```java
RestClient scores = restClientBuilder
        .requestInterceptor(new AllowanceInterceptor(steward, "scores-api", 1))   // 1 call each
        .build();

scores.get().uri("/fixtures/{league}", "PL").retrieve().body(Fixtures.class);   // checked, sent, counted
```

### Java's HttpClient

Wrapped once, it's still an `HttpClient`, and every request is checked and counted, `sendAsync` too:

```java
HttpClient scores = new AllowanceHttpClient(HttpClient.newHttpClient(), steward, "scores-api", 1);   // 1 call each
scores.send(request, BodyHandlers.ofString());                            // checked, sent, counted
```

### Vendor SDK

A vendor's SDK, Jersey, OkHttp: wrap each call in `spend`. A reactive `WebClient` only with `.block()` inside
`spend`, as it counts when the call returns.

```java
Fixtures f = steward.spend("scores-api", 1, () -> sdk.fixtures("PL"));    // checked, run, counted
```

### Annotations

Or mark the method that makes the call. It's counted once per method call, at the cost you declare.

```java
@Spends(resource = "scores-api", cost = 1)
public Fixtures fixtures(String league) { ... }   // checked, run, counted
```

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

### Arguments

In the order each call takes them:

| Call | 1st | 2nd | 3rd | 4th |
|---|---|---|---|---|
| `new AllowanceInterceptor(...)` | `steward` | `resource` | `cost` | |
| `new AllowanceHttpClient(...)` | `client` | `steward` | `resource` | `cost` |
| `steward.spend(...)` | `resource` | `cost` | `call` | |
| `steward.spend(...)`, the cost from the response | `resource` | `most` | `call` | `cost` |

| Argument | What it is | Required |
|---|---|---|
| `steward` | the `Steward` (in Spring Boot, the bean) | yes |
| `client` | the `HttpClient` it wraps | yes |
| `resource` | which allowance the calls spend (such as `"scores-api"`) | yes |
| `cost` | what each call costs, until the API says (such as `1`); after `most`, a function working it out from the response (such as nothing for an empty one) | yes |
| `most` | the most it may cost, checked before it runs (such as `100`) | yes |
| `call` | the work itself, such as `() -> sdk.fixtures("PL")` | yes |

### Annotations

| Annotation | What it sets | Required | Default |
|---|---|---|---|
| `@Spends(cost = 1)` | what each call costs | no | 1 |
| `@Spends(priority = Priority.OPTIONAL)` | the method's own [priority](/steward/usage/priorities/) | no | the caller's, else `NORMAL` |
| `@Spends(resource = "scores-api")` | which allowance the method's calls spend | yes | – |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/set-up/allowances/usage-headers/">&larr; Usage Headers</a>
<a href="/steward/set-up/refused-calls/">Refused Calls &rarr;</a>
</nav>
