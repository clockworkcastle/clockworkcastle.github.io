---
title: 'Endpoints'
permalink: /steward/apis/endpoints/
nav_order: 1
parent: 'APIs'
grand_parent: 'Steward'
---

# Endpoints

{% raw %}
How your app calls the API. Best, define the endpoints you use once, as a Spring HTTP service interface: Steward then
knows every call your app can make to the API. It checks and counts each one, knows which are due, saves the responses
with your code, works out what they cost, and makes [plans](/steward/fetching/plans-from-endpoints/) from them, with no costs or counts
to write down ([Fetching](/steward/fetching/)). Where you can't, such as when using the API's own SDK, its calls are checked and counted,
but nothing more.

<div class="tabs-begin"></div>

### HTTP Interface

##### Define The API's Endpoints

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
code and plan, add Steward's annotations ([Fetching](/steward/fetching/)).

##### Register It

<div class="tabs-begin"></div>

###### In Spring Boot

Two parts, both needed. First, put the interface in an HTTP service group named like its
[allowance](/steward/apis/allowances/) (the next step):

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

###### Without Spring Boot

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

##### Call It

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
due and plan a day's calls, see [Fetching](/steward/fetching/). Most APIs need a key: [API Keys](/steward/apis/api-keys/).

### The API's Own SDK

Checked and counted only: with no interface, Steward doesn't know which calls are due, doesn't save the
responses, and can't make plans from them.

When the API comes with its own Java library (such as Stripe's or AWS's), and you'd rather use that than define its
endpoints. You never see its HTTP requests, so wrap each of its calls in `spend`, with what it costs. A reactive `WebClient` only with
`.block()` inside `spend`, as it counts when the call returns.

The calls, the same with or without Spring Boot:

```java
class ScoresClient {
    private final Steward steward;
    private final ScoresSdk sdk;                    // the API's own library, not yours or Steward's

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

<div class="tabs-begin"></div>

###### In Spring Boot

Make it a bean with the `Steward` bean:

```java
@Bean
ScoresClient scoresClient(Steward steward, ScoresSdk sdk) {
    return new ScoresClient(steward, sdk);
}
```

###### Without Spring Boot

With the `Steward` you created:

```java
ScoresClient scoresClient = new ScoresClient(steward, new ScoresSdk());
```

<div class="tabs-end"></div>

**Or, in Spring Boot, mark the methods** with `@Spends` instead of wrapping them: the same, counted once per method
call at a fixed cost (1 unless you say), so `odds`, whose cost depends on its arguments, is better with `spend`.

```java
@Service
class ScoresClient {
    private final ScoresSdk sdk;

    ScoresClient(ScoresSdk sdk) { this.sdk = sdk; }

    @Spends(resource = "scores-api")
    List<Fixture> fixtures(String league) { return sdk.fixtures(league); }   // checked, run, counted
    // ... and the same on each other method
}
```

`@Spends` needs Spring to wrap the bean: without Spring Boot, use `spend`.

### Java's HttpClient

Checked and counted only: with no interface, Steward doesn't know which calls are due, doesn't save the
responses, and can't make plans from them.

For Java's own `HttpClient`, in an app that doesn't want Spring's jars at all. Wrapped once, it's still an `HttpClient`, and every request is checked and counted,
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

<div class="tabs-begin"></div>

###### In Spring Boot

Make it a bean with the wrapped client:

```java
@Bean
ScoresClient scoresClient(Steward steward, JsonMapper json) {
    return new ScoresClient(new AllowanceHttpClient(HttpClient.newHttpClient(), steward, "scores-api", 1), json);
}
```

###### Without Spring Boot

Wrap it where you create it:

```java
HttpClient http = new AllowanceHttpClient(HttpClient.newHttpClient(), steward, "scores-api", 1);   // 1 call each
ScoresClient scoresClient = new ScoresClient(http, JsonMapper.builder().build());
```

<div class="tabs-end"></div>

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

### @Spends

| Annotation | What it sets | Required | Default |
|---|---|---|---|
| `@Spends(cost = 1)` | what each call costs | no | 1 |
| `@Spends(priority = Priority.OPTIONAL)` | the method's own [priority](/steward/usage/priorities/) | no | the caller's, else `NORMAL` |
| `@Spends(resource = "scores-api")` | which allowance the method's calls spend | yes | – |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/apis/">&larr; APIs</a>
<a href="/steward/apis/api-keys/">API Keys &rarr;</a>
</nav>
