---
title: 'Clients'
permalink: /steward/set-up/clients/
nav_order: 2
parent: 'Set Up'
grand_parent: 'Steward'
has_children: true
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

**In Spring Boot**, register the interface in an HTTP service group named like its allowance, and ask for the
`ScoresApi` bean:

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

```java
scoresApi.fixtures("PL");                                                 // checked, sent, counted, saved
```

**Without Spring Boot**, build the client with Spring's `HttpServiceProxyFactory` and use the client `register` gives
back:

```java
RestClient client = RestClient.builder()
        .baseUrl("https://api.football-scores.example")
        .requestInterceptor(new AllowanceInterceptor(steward, "scores-api", 1))
        .build();
ScoresApi raw = HttpServiceProxyFactory.builderFor(RestClientAdapter.create(client)).build()
        .createClient(ScoresApi.class);

Endpoints endpoints = new Endpoints(steward, Map.of(                    // the beans its expressions name
        "settings", settings, "fixtureRepository", fixtures, "resultRepository", results,
        "squadSaver", squads, "oddsRepository", odds));
ScoresApi scoresApi = endpoints.register(ScoresApi.class, raw, "scores-api");

scoresApi.fixtures("PL");                                                 // checked, sent, counted, saved
```

Either way, the `ScoresApi` your code is given is Steward's: its calls are checked, counted, saved and noted, and
`Endpoints` [reads](/steward/endpoints/reading/) and gives a [plan](/steward/endpoints/plans-from-endpoints/) its calls. Without Spring Boot, the app needs
Spring's `spring-web`, `spring-expression` and `spring-tx` jars: the libraries, not a Spring app.

### RestClient

For calls written by hand with Spring's `RestClient`. Every call through it is checked and counted, at the cost you
give (1 here); the API's headers correct the count after each call.

The calls, the same with or without Spring Boot:

```java
class ScoresClient {
    private final RestClient scores;

    ScoresClient(RestClient scores) { this.scores = scores; }

    List<Fixture> fixtures(String league) {
        return scores.get().uri("/fixtures/{league}", league).retrieve().body(new ParameterizedTypeReference<>() {});
    }

    Results results(String league, int page) {                            // your own loop over the pages
        return scores.get().uri("/results/{league}?page={page}", league, page).retrieve().body(Results.class);
    }

    Squad squad(long id) {
        return scores.get().uri("/teams/{id}/squad", id).retrieve().body(Squad.class);
    }

    EventOdds odds(String event, List<String> markets, List<String> regions) {   // checked at 1, the headers say more
        return scores.get().uri(b -> b.path("/odds/{event}").queryParam("markets", markets)
                .queryParam("regions", regions).build(event)).retrieve().body(EventOdds.class);
    }

    Live live(long id)              { return scores.get().uri("/matches/{id}/live", id).retrieve().body(Live.class); }
    Stats stats(long id)            { return scores.get().uri("/matches/{id}/stats", id).retrieve().body(Stats.class); }
    MatchEvent event(long id, int n) {
        return scores.get().uri("/matches/{id}/events/{n}", id, n).retrieve().body(MatchEvent.class);
    }
}
```

**In Spring Boot**, build the `RestClient` from the `RestClient.Builder` bean:

```java
@Bean
ScoresClient scoresClient(RestClient.Builder builder, Steward steward) {
    return new ScoresClient(builder.baseUrl("https://api.football-scores.example")
            .requestInterceptor(new AllowanceInterceptor(steward, "scores-api", 1))   // 1 call each
            .build());
}
```

**Without Spring Boot**, the same with `RestClient.builder()`:

```java
ScoresClient scoresClient = new ScoresClient(RestClient.builder()
        .baseUrl("https://api.football-scores.example")
        .requestInterceptor(new AllowanceInterceptor(steward, "scores-api", 1))       // 1 call each
        .build());
```

### Java's HttpClient

For Java's own `HttpClient`. Wrapped once, it's still an `HttpClient`, and every request is checked and counted,
`sendAsync` too, at the cost you give (1 here); the API's headers correct the count after each call.

The calls, the same with or without Spring Boot:

```java
class ScoresClient {
    private static final String BASE = "https://api.football-scores.example";
    private final HttpClient http;
    private final JsonMapper json;

    ScoresClient(HttpClient http, JsonMapper json) { this.http = http; this.json = json; }

    List<Fixture> fixtures(String league)    { return get("/fixtures/" + league, new TypeReference<>() {}); }
    Results results(String league, int page) { return get("/results/" + league + "?page=" + page, new TypeReference<>() {}); }
    Squad squad(long id)                     { return get("/teams/" + id + "/squad", new TypeReference<>() {}); }

    EventOdds odds(String event, List<String> markets, List<String> regions) {   // checked at 1, the headers say more
        return get("/odds/" + event + "?markets=" + String.join(",", markets)
                + "&regions=" + String.join(",", regions), new TypeReference<>() {});
    }

    Live live(long id)               { return get("/matches/" + id + "/live", new TypeReference<>() {}); }
    Stats stats(long id)             { return get("/matches/" + id + "/stats", new TypeReference<>() {}); }
    MatchEvent event(long id, int n) { return get("/matches/" + id + "/events/" + n, new TypeReference<>() {}); }

    private <T> T get(String path, TypeReference<T> type) {
        HttpRequest request = HttpRequest.newBuilder(URI.create(BASE + path)).build();
        try {
            return json.readValue(http.send(request, BodyHandlers.ofString()).body(), type);   // checked, sent, counted
        } catch (IOException | InterruptedException e) {
            throw new IllegalStateException(e);
        }
    }
}
```

**In Spring Boot**, make it a bean with the wrapped client:

```java
@Bean
ScoresClient scoresClient(Steward steward, JsonMapper json) {
    return new ScoresClient(new AllowanceHttpClient(HttpClient.newHttpClient(), steward, "scores-api", 1), json);
}
```

**Without Spring Boot**, wrap it where you create it:

```java
HttpClient http = new AllowanceHttpClient(HttpClient.newHttpClient(), steward, "scores-api", 1);   // 1 call each
ScoresClient scoresClient = new ScoresClient(http, JsonMapper.builder().build());
```

### Vendor SDK

For a vendor's SDK, Jersey or OkHttp: wrap each call in `spend`, with what it costs. A reactive `WebClient` only with
`.block()` inside `spend`, as it counts when the call returns.

The calls, the same with or without Spring Boot:

```java
class ScoresClient {
    private final Steward steward;
    private final ScoresSdk sdk;

    ScoresClient(Steward steward, ScoresSdk sdk) { this.steward = steward; this.sdk = sdk; }

    List<Fixture> fixtures(String league)    { return steward.spend("scores-api", 1, () -> sdk.fixtures(league)); }
    Results results(String league, int page) { return steward.spend("scores-api", 1, () -> sdk.results(league, page)); }
    Squad squad(long id)                     { return steward.spend("scores-api", 1, () -> sdk.squad(id)); }

    EventOdds odds(String event, List<String> markets, List<String> regions) {
        return steward.spend("scores-api", markets.size() * regions.size(),           // its cost, known before
                () -> sdk.odds(event, markets, regions));
    }

    Live live(long id)               { return steward.spend("scores-api", 1, () -> sdk.live(id)); }
    Stats stats(long id)             { return steward.spend("scores-api", 1, () -> sdk.stats(id)); }
    MatchEvent event(long id, int n) { return steward.spend("scores-api", 1, () -> sdk.event(id, n)); }
}
```

**In Spring Boot**, make it a bean with the `Steward` bean:

```java
@Bean
ScoresClient scoresClient(Steward steward, ScoresSdk sdk) {
    return new ScoresClient(steward, sdk);
}
```

**Without Spring Boot**, with the `Steward` you created:

```java
ScoresClient scoresClient = new ScoresClient(steward, new ScoresSdk());
```

### Annotations

Mark each method that makes a call. It's counted once per method call, at the cost you declare: a fixed number (1
unless you say), so `odds`, whose cost depends on its arguments, is counted at 1. For that, use `spend`
([Vendor SDK](/steward/set-up/clients/#vendor-sdk)).

**In Spring Boot**, on the methods of any bean:

```java
@Service
class ScoresClient {
    private final ScoresSdk sdk;

    ScoresClient(ScoresSdk sdk) { this.sdk = sdk; }

    @Spends(resource = "scores-api") List<Fixture> fixtures(String league)    { return sdk.fixtures(league); }
    @Spends(resource = "scores-api") Results results(String league, int page) { return sdk.results(league, page); }
    @Spends(resource = "scores-api") Squad squad(long id)                     { return sdk.squad(id); }
    @Spends(resource = "scores-api") EventOdds odds(String event, List<String> markets, List<String> regions) {
        return sdk.odds(event, markets, regions);
    }
    @Spends(resource = "scores-api") Live live(long id)               { return sdk.live(id); }
    @Spends(resource = "scores-api") Stats stats(long id)             { return sdk.stats(id); }
    @Spends(resource = "scores-api") MatchEvent event(long id, int n) { return sdk.event(id, n); }
}
```

**Without Spring Boot**, there's no `@Spends`: it needs Spring to wrap the bean. Use `spend` instead
([Vendor SDK](/steward/set-up/clients/#vendor-sdk)).

<div class="tabs-end"></div>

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
<a href="/steward/set-up/clients/api-keys/">API Keys &rarr;</a>
</nav>
