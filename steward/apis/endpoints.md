---
title: 'Endpoints'
permalink: /steward/apis/endpoints/
nav_order: 1
parent: 'APIs'
grand_parent: 'Steward'
---

# Endpoints

{% raw %}
Define each endpoint of the API you're using. Every call your app makes to it goes through Steward, which stops any call
that would go over your [allowance](/steward/apis/allowances/) and saves the last of it for [important](/steward/spending/priorities/) calls. You can
then [estimate](/steward/planning/plans/#estimate) how many calls a task will use, see its [breakdown](/steward/planning/plans/#breakdown), [confirm](/steward/planning/plans/#confirmation)
with the user before spending, and [run](/steward/planning/plans/#run) only the calls whose data is stale and needs fetching again.

Define them in one of three ways:

- **Spring HTTP interface** (recommended) – needs the least code.
- **Java's `HttpClient`** – for apps without Spring.
- **Vendor SDK** – the API's own Java library.

<div class="tabs-begin"></div>

### HTTP Interface

#### Define The API's Endpoints

The external API's endpoints you use, one method each: Spring's annotations for the HTTP call, and Steward's for
what's true of each endpoint (when its data goes stale, what it costs). Nothing from your app.

```java
@HttpExchange
public interface ScoresApi {

    @GetExchange("/fixtures/{league}")
    @StaleAfter("6h")                                   // due again once it's 6 hours old
    List<Fixture> fixtures(@PathVariable String league);

    @GetExchange("/results/{league}")
    @Pages(param = "page", atMost = 5, until = "#response.page() >= #response.totalPages()")
    @Importance(Priority.OPTIONAL)                      // only while plenty is left
    @StaleAfter("forever")                              // last season never changes
    Results results(@PathVariable String league, @RequestParam int page);

    @GetExchange("/teams/{id}/squad")
    @StaleAfter("1d")
    Squad squad(@PathVariable long id);

    @GetExchange("/odds/{event}")
    @StaleAfter("10m")
    @Cost("#markets.size() * #regions.size()")          // 1 per market per region
    EventOdds odds(@PathVariable String event, @RequestParam List<String> markets, @RequestParam List<String> regions);

    @GetExchange("/matches/{id}/live")                  // live: no @StaleAfter, so every call goes out
    Live live(@PathVariable long id);

    @GetExchange("/matches/{id}/stats")
    Stats stats(@PathVariable long id);

    @GetExchange("/matches/{id}/events/{n}")
    MatchEvent event(@PathVariable long id, @PathVariable int n);
}
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

##### Annotations

| Annotation | From | What it says | Default |
|---|---|---|---|
| `@Cost("1")`{:.language-java .highlight}, `@Cost("#markets.size() * #regions.size()")`{:.language-java .highlight} | Steward | what one call costs, worked out before it's sent: a number, an expression over its arguments (`#markets` is its `markets` parameter), or your own bean's method ([any rule](/steward/planning/each-calls-values/)) | learnt from the API's headers; 1 until then |
| `@DeleteExchange`{:.language-java .highlight}, `@PatchExchange`{:.language-java .highlight}, `@PostExchange`{:.language-java .highlight}, `@PutExchange`{:.language-java .highlight} | Spring | the same as `@GetExchange`{:.language-java .highlight}, for DELETE, PATCH, POST and PUT | – |
| `@GetExchange("/fixtures/{league}")`{:.language-java .highlight} | Spring | send a GET request to this path | – |
| `@HttpExchange`{:.language-java .highlight} | Spring | on the interface: it's an HTTP client; with a path, the start every method's path shares | – |
| `@Importance(Priority.OPTIONAL)`{:.language-java .highlight} | Steward | how important its calls are: the [priority](/steward/spending/priorities/) they run at | `Priority.NORMAL` |
| `@Pages(param = "page", atMost = 5, until = "…")`{:.language-java .highlight} | Steward | it comes a page at a time, until the response says it's the last | one page |
| `@PathVariable`{:.language-java .highlight} | Spring | this parameter fills `{league}` in the path | – |
| `@RequestBody`{:.language-java .highlight} | Spring | this parameter is sent as the request's body | – |
| `@RequestHeader("X-Season")`{:.language-java .highlight} | Spring | this parameter is sent as a header | – |
| `@RequestParam`{:.language-java .highlight} | Spring | this parameter is sent in the query: `?page=2` | – |
| `@StaleAfter("6h")`{:.language-java .highlight} | Steward | how long after it's fetched its data goes stale and it's due again: a duration or `forever` | always due |

The rest of Steward's annotations say which calls your app makes (`@ForEach`, `@With`) and where their responses go
(`@SaveWith`), so they name your app's own beans: they're in [Fetching](/steward/fetching/), with the [full list](/steward/reference/annotations/).

#### Register It

<div class="tabs-begin"></div>

##### In Spring Boot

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

`new AllowanceInterceptor(steward, resource, cost)`: the `Steward`, which allowance the calls spend (`"scores-api"`), and
what each costs until the API's headers say (`1`; an endpoint's own `@Cost` or learnt cost comes first).

<div class="tabs-end"></div>

#### Call It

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

A call that would go over the allowance isn't sent ([When A Call Is Refused](/steward/spending/when-a-call-is-refused/)). To fetch only what's
due and plan a day's calls, see [Fetching](/steward/fetching/). Most APIs need a key: [API Keys](/steward/apis/api-keys/).

### Java's HttpClient

For Java's own `HttpClient`, in an app that doesn't want Spring's jars at all. Wrapped by Steward, every request is
checked and counted from the API's own numbers, `sendAsync` too.

#### Define The API's Endpoints

Each endpoint you use, defined once with `steward.call`, with what's true of it:

```java
class ScoresCalls {
    private static final String BASE = "https://api.football-scores.example";
    private final HttpClient http;
    private final JsonMapper json;

    final HandCall<String, List<Fixture>> fixtures;
    final HandCall<String, Results> results;
    final HandCall<Long, Squad> squad;
    final HandCall<OddsRequest, EventOdds> odds;
    final HandCall<Long, Live> live;

    ScoresCalls(Steward steward, HttpClient http, JsonMapper json) {
        this.http = http;
        this.json = json;
        fixtures = steward.call("scores-api", "fixtures")
                .fetch((String league) -> get("/fixtures/" + league, new TypeReference<List<Fixture>>() {}))
                .staleAfter(Duration.ofHours(6));
        results = steward.call("scores-api", "results")
                .fetchPage((String league, Integer page) -> get("/results/" + league + "?page=" + page, new TypeReference<Results>() {}))
                .pages(5, r -> r.page() >= r.totalPages())
                .importance(Priority.OPTIONAL)
                .staleAfter(StalenessPolicy.FOREVER);
        squad = steward.call("scores-api", "squad")
                .fetch((Long id) -> get("/teams/" + id + "/squad", new TypeReference<Squad>() {}))
                .staleAfter(Duration.ofDays(1));
        odds = steward.call("scores-api", "odds")
                .fetch((OddsRequest o) -> get("/odds/" + o.event() + "?markets=" + String.join(",", o.markets())
                        + "&regions=" + String.join(",", o.regions()), new TypeReference<EventOdds>() {}))
                .cost(o -> (long) o.markets().size() * o.regions().size())
                .staleAfter(Duration.ofMinutes(10));
        live = steward.call("scores-api", "live")                  // live: no stale-after, so every call goes out
                .fetch((Long id) -> get("/matches/" + id + "/live", new TypeReference<Live>() {}));
    }

    private <T> T get(String path, TypeReference<T> type) {
        HttpRequest request = HttpRequest.newBuilder(URI.create(BASE + path)).build();
        try {
            return json.readValue(http.send(request, BodyHandlers.ofString()).body(), type);
        } catch (IOException | InterruptedException e) {
            throw new IllegalStateException(e);
        }
    }
}

record OddsRequest(String event, List<String> markets, List<String> regions) { }
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

| Method | What it says | Default |
|---|---|---|
| `steward.call(resource, name)` | which allowance its calls spend, and its name (Steward's record of when it was fetched, and `call:` [rules](/steward/fetching/when-its-due/)) | – |
| `.cost(2)`, `.cost(arg -> …)` | what one call costs: a number, or worked out from its argument | learnt from the API's numbers; 1 until then |
| `.fetch(arg -> …)`, `.fetchPage((arg, page) -> …)` | the call itself, from its argument (a record when it needs several values) | – |
| `.importance(Priority.OPTIONAL)` | how important its calls are: the [priority](/steward/spending/priorities/) they run at | `Priority.NORMAL` |
| `.pages(5, response -> …)` | with `fetchPage`: at most this many pages, until a response says it's the last | one page |
| `.staleAfter(Duration.ofHours(6))` | how long after it's fetched its data goes stale and it's due again (`StalenessPolicy.FOREVER`: never) | always due |

The rest of what an endpoint has (`.forEach`, `.saveWith`, `.has`, `.after`, `.stepByStep`) names your app's own code:
see [Without An Interface](/steward/fetching/without-an-interface/) in Fetching.

#### Register It

Give it Java's `HttpClient` wrapped by Steward, so each request is counted from the API's own numbers (and not counted
again by the call). The wrapper takes the `HttpClient`, the `Steward`, the allowance and what a request costs until
the API says (`1`; a call's own `.cost` comes first).

<div class="tabs-begin"></div>

##### In Spring Boot

```java
@Bean
ScoresCalls scoresCalls(Steward steward, JsonMapper json) {
    return new ScoresCalls(steward, new AllowanceHttpClient(HttpClient.newHttpClient(), steward, "scores-api", 1), json);
}
```

##### Without Spring Boot

```java
HttpClient http = new AllowanceHttpClient(HttpClient.newHttpClient(), steward, "scores-api", 1);
ScoresCalls scores = new ScoresCalls(steward, http, JsonMapper.builder().build());
```

<div class="tabs-end"></div>

#### Call It

```java
List<Fixture> fixtures = scores.fixtures.call("PL");                     // checked, sent, counted
Results results = scores.results.call("PL");                             // every page
EventOdds odds = scores.odds.call(new OddsRequest("ev-123", List.of("h2h"), List.of("uk")));
Live live = scores.live.call(9001L);
```

To fetch only what's due and plan a day's calls, see [Fetching](/steward/fetching/). Most APIs need a key: [API Keys](/steward/apis/api-keys/).

### Vendor SDK

A vendor's SDK is the API's own Java library, from the API's makers (such as Stripe's or AWS's). Use this when you'd
rather call that than define the API's endpoints. Everything works as with the interface, but one thing: an SDK
usually hides the API's own numbers, so costs are learnt only when it shows them (`.countFrom`).

#### Define The API's Endpoints

Each endpoint you use, defined once with `steward.call`, its `fetch` calling the SDK:

```java
class ScoresCalls {
    final HandCall<String, List<Fixture>> fixtures;
    final HandCall<String, Results> results;
    final HandCall<Long, Squad> squad;
    final HandCall<OddsRequest, EventOdds> odds;
    final HandCall<Long, Live> live;

    ScoresCalls(Steward steward, ScoresSdk sdk) {               // ScoresSdk: the API's own library
        fixtures = steward.call("scores-api", "fixtures")
                .fetch((String league) -> sdk.fixtures(league))
                .staleAfter(Duration.ofHours(6));
        results = steward.call("scores-api", "results")
                .fetchPage((String league, Integer page) -> sdk.results(league, page))
                .pages(5, r -> r.page() >= r.totalPages())
                .importance(Priority.OPTIONAL)
                .staleAfter(StalenessPolicy.FOREVER);
        squad = steward.call("scores-api", "squad")
                .fetch((Long id) -> sdk.squad(id))
                .staleAfter(Duration.ofDays(1));
        odds = steward.call("scores-api", "odds")
                .fetch((OddsRequest o) -> sdk.odds(o.event(), o.markets(), o.regions()))
                .cost(o -> (long) o.markets().size() * o.regions().size())
                .staleAfter(Duration.ofMinutes(10));
        live = steward.call("scores-api", "live")                  // live: no stale-after, so every call goes out
                .fetch((Long id) -> sdk.live(id));
    }
}

record OddsRequest(String event, List<String> markets, List<String> regions) { }
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

| Method | What it says | Default |
|---|---|---|
| `steward.call(resource, name)` | which allowance its calls spend, and its name (Steward's record of when it was fetched, and `call:` [rules](/steward/fetching/when-its-due/)) | – |
| `.cost(2)`, `.cost(arg -> …)` | what one call costs: a number, or worked out from its argument | learnt from the API's numbers (with `.countFrom`); 1 until then |
| `.countFrom(response -> …)` | where the SDK's response says the API's remaining count, if it does: costs are learnt from it | not learnt |
| `.fetch(arg -> …)`, `.fetchPage((arg, page) -> …)` | the SDK call, from its argument (a record when it needs several values) | – |
| `.importance(Priority.OPTIONAL)` | how important its calls are: the [priority](/steward/spending/priorities/) they run at | `Priority.NORMAL` |
| `.pages(5, response -> …)` | with `fetchPage`: at most this many pages, until a response says it's the last | one page |
| `.staleAfter(Duration.ofHours(6))` | how long after it's fetched its data goes stale and it's due again (`StalenessPolicy.FOREVER`: never) | always due |

The rest of what an endpoint has (`.forEach`, `.saveWith`, `.has`, `.after`, `.stepByStep`) names your app's own code:
see [Without An Interface](/steward/fetching/without-an-interface/) in Fetching.

#### Register It

<div class="tabs-begin"></div>

##### In Spring Boot

```java
@Bean
ScoresCalls scoresCalls(Steward steward, ScoresSdk sdk) {
    return new ScoresCalls(steward, sdk);
}
```

##### Without Spring Boot

```java
ScoresCalls scores = new ScoresCalls(steward, new ScoresSdk());
```

<div class="tabs-end"></div>

#### Call It

```java
List<Fixture> fixtures = scores.fixtures.call("PL");                     // checked, run, counted
Results results = scores.results.call("PL");                             // every page
EventOdds odds = scores.odds.call(new OddsRequest("ev-123", List.of("h2h"), List.of("uk")));
Live live = scores.live.call(9001L);
```

To fetch only what's due and plan a day's calls, see [Fetching](/steward/fetching/).

For a single call you don't need to define, `steward.call` without a name checks and counts it:

```java
EventOdds odds = steward.call("scores-api").cost(2).importance(Priority.OPTIONAL).run(() -> sdk.odds("ev-1", markets, regions));
List<Fixture> found = steward.call("scores-api").costAtMost(1)
        .run(() -> sdk.search("Arsenal"), r -> r.isEmpty() ? 0 : 1);     // the cost from the response: nothing when empty
```

In Spring Boot, `@Spends(resource = "scores-api", cost = 2)` on a method of a bean does the same as a single call.

<div class="tabs-end"></div>
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/apis/">&larr; APIs</a>
<a href="/steward/apis/api-keys/">API Keys &rarr;</a>
</nav>
