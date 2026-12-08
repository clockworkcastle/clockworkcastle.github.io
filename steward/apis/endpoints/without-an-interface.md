---
title: 'Without An Interface'
permalink: /steward/apis/endpoints/without-an-interface/
nav_order: 1
parent: 'Endpoints'
grand_parent: 'APIs'
---

# Without An Interface

{% raw %}
For an API you can't define as an [interface](/steward/apis/endpoints/):

- **A vendor's SDK** – you never see its HTTP calls, so there's nothing to define.
- **Java's own `HttpClient`** – in an app that doesn't want Spring's jars at all.

Each call is checked before it's sent and counted after, but that's all: Steward doesn't know which are due, doesn't
save the responses, and can't make plans from them. The same calls each way, as one `ScoresClient` class:

<div class="tabs-begin"></div>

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

For a vendor's SDK, Jersey or OkHttp, where you never see the HTTP request: wrap each call in `spend`, with what it
costs. A reactive `WebClient` only with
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
<a href="/steward/apis/endpoints/">&larr; Endpoints</a>
<a href="/steward/apis/api-keys/">API Keys &rarr;</a>
</nav>
