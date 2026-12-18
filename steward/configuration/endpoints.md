---
title: 'Endpoints'
permalink: /steward/configuration/endpoints/
nav_order: 1
parent: 'Configuration'
grand_parent: 'Steward'
---

# Endpoints

{% raw %}
Define each endpoint of the API you're using. Every call your app makes to it goes through Steward, which [stops](/steward/usage/spend/when-a-call-is-refused/) any call
that would go over your [allowance](/steward/configuration/allowances/) and saves the last of it for [important](/steward/usage/spend/priorities/) calls. You can
then [estimate](/steward/usage/plan/plans/#estimate) how many calls a task will use, see its [breakdown](/steward/usage/plan/plans/#breakdown), [confirm](/steward/usage/plan/plans/#confirmation)
with the user before spending, and [run](/steward/usage/plan/plans/) only the calls whose data is stale and needs fetching again.

Define them in one of three ways:

- **Spring HTTP interface** (recommended) – needs the least code.
- **Java HttpClient** – for apps without Spring.
- **Vendor SDK** – the API's own Java library.

Steward has nothing to do with authentication: add the API's key or token as you would without Steward, in an
interceptor, your class or the SDK. Don't make it an argument of the interface's methods; Steward never stores one,
and skips a parameter named `key`, `apiKey`, `api_key`, `token` or `access_token` if you do.

<div class="tabs-begin"></div>

### HTTP Interface

#### Define Endpoints

Define an `@HttpExchange` interface, with one method for each endpoint you use. Spring's annotations describe the request, and Steward's describe the endpoint:
what a call costs, how important it is, and when its data goes stale.

<div class="code-tabs-begin"></div>

```java
@HttpExchange
public interface ScoresApi {

    @GetExchange("/fixtures/{league}")
    @StaleAfter("6h")                                   // due again once it's 6 hours old
    List<Fixture> fixtures(@PathVariable String league);

    @GetExchange("/results/{league}")
    @Pages(param = "page", atMost = 5, until = LastResultsPage.class)
    @Importance(Priority.OPTIONAL)                      // only while plenty is left
    @StaleAfter("forever")                              // last season never changes
    Results results(@PathVariable String league, @RequestParam int page);

    @GetExchange("/teams/{id}/squad")
    @StaleAfter("1d")
    Squad squad(@PathVariable long id);

    @GetExchange("/odds/{event}")
    @StaleAfter("10m")
    @Cost(1)                                            // 1 per market per region
    EventOdds odds(@PathVariable String event, @RequestParam @CostEach List<String> markets,
                   @RequestParam @CostEach List<String> regions);

    @GetExchange("/matches/{id}/live")                  // live: no @StaleAfter, so every call goes out
    Live live(@PathVariable long id);

    @GetExchange("/matches/{id}/stats")
    Stats stats(@PathVariable long id);

    @GetExchange("/matches/{id}/events/{n}")
    MatchEvent event(@PathVariable long id, @PathVariable int n);
}
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

#### Annotations

| Annotation | From | What it says | Default |
|---|---|---|---|
| `@Cost(1)`{:.language-java .highlight} | Steward | what one call costs, before it's sent; on the interface, every method without its own ([any rule](/steward/usage/plan/each-calls-values/)) | learnt from the API's headers; 1 until then |
| `@CostEach`{:.language-java .highlight} | Steward | on a parameter: the cost multiplies by its items (a list's size, a comma-separated text's parts, a number) | – |
| `@DeleteExchange`{:.language-java .highlight}, `@PatchExchange`{:.language-java .highlight}, `@PostExchange`{:.language-java .highlight}, `@PutExchange`{:.language-java .highlight} | Spring | the same as `@GetExchange`{:.language-java .highlight}, for DELETE, PATCH, POST and PUT | – |
| `@GetExchange("/fixtures/{league}")`{:.language-java .highlight} | Spring | send a GET request to this path | – |
| `@HttpExchange`{:.language-java .highlight} | Spring | on the interface: it's an HTTP client; with a path, the start every method's path shares | – |
| `@Importance(Priority.OPTIONAL)`{:.language-java .highlight} | Steward | how important its calls are: the [priority](/steward/usage/spend/priorities/) they run at | `Priority.NORMAL` |
| `@Pages(param = "page", atMost = 5, until = LastResultsPage.class)`{:.language-java .highlight} | Steward | it comes a page at a time, until your class says the response was the last; `expect = SeasonSaved.class`: how many pages your class expects a call to take (empty: not known), counted before what Steward has learnt or `atMost` | one page |
| `@PathVariable`{:.language-java .highlight} | Spring | this parameter fills `{league}` in the path | – |
| `@RequestBody`{:.language-java .highlight} | Spring | this parameter is sent as the request's body | – |
| `@RequestHeader("X-Season")`{:.language-java .highlight} | Spring | this parameter is sent as a header | – |
| `@RequestParam`{:.language-java .highlight} | Spring | this parameter is sent in the query: `?page=2` | – |
| `@StaleAfter("6h")`{:.language-java .highlight} | Steward | how long after it's fetched its data goes stale and it's due again: a duration or `forever` | always due |
| `@StaleOn(GameFinished.class)`{:.language-java .highlight} | Steward | the [actions](/steward/usage/plan/work/#actions) it goes stale on; `now = true`: fetched straight away | never by an action |
| `@Describe(what, why, group)`{:.language-java .highlight} | Steward | how its calls read in [lists of calls](/steward/usage/plan/plans/#breakdown) | its name and values |

<div class="code-tabs-end"></div>

#### Register It

<div class="tabs-begin"></div>

##### In Spring Boot

Put the interface in an HTTP service group with the same name as its [allowance](/steward/configuration/allowances/):

```java
@Configuration(proxyBeanMethods = false)
@ImportHttpServices(group = "scores-api", types = ScoresApi.class)
class ApiConfig { }
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

Give the group the API's address in `application.yaml`:

```yaml
spring:
  http:
    serviceclient:
      scores-api:
        base-url: https://api.football-scores.example
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

Then use the `ScoresApi` bean wherever you need it.

##### Without Spring Boot

Build the client with Spring's `HttpServiceProxyFactory`, and give it to `register`:

```java
RestClient client = RestClient.builder()
        .baseUrl("https://api.football-scores.example")
        .requestInterceptor(new AllowanceInterceptor(steward, "scores-api", 1))
        .build();
ScoresApi raw = HttpServiceProxyFactory.builderFor(RestClientAdapter.create(client)).build()
        .createClient(ScoresApi.class);

StewardEndpoints endpoints = new StewardEndpoints(steward);                                // steward: see Allowances
ScoresApi scoresApi = endpoints.register(ScoresApi.class, raw, "scores-api");   // use this one, not raw
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

Your app needs Spring's `spring-web` and `spring-tx` libraries, but not Spring Boot.

`AllowanceInterceptor` takes the `Steward`, the allowance's name, and what a call costs until the API's headers say. An
endpoint's own `@Cost` comes first.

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

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

### Java HttpClient

#### Define Endpoints

First, define the interface. It's the same as the HTTP interface, but without Spring's request annotations. Mark it
with `@Spends`:

<div class="code-tabs-begin"></div>

```java
@Spends("scores-api")
public interface ScoresApi {

    @StaleAfter("6h")
    List<Fixture> fixtures(String league);

    @Pages(param = "page", atMost = 5, until = LastResultsPage.class)
    @Importance(Priority.OPTIONAL)
    @StaleAfter("forever")
    Results results(String league, int page);

    @StaleAfter("1d")
    Squad squad(long id);

    @Cost(1)                                            // 1 per market per region
    @StaleAfter("10m")
    EventOdds odds(String event, @CostEach List<String> markets, @CostEach List<String> regions);

    Live live(long id);

    Stats stats(long id);

    MatchEvent event(long id, int n);
}
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

#### Annotations

| Annotation | What it says | Default |
|---|---|---|
| `@Cost(1)`{:.language-java .highlight} | what one call costs, before it's sent; on the interface, every method without its own ([any rule](/steward/usage/plan/each-calls-values/)) | learnt from the API's headers; 1 until then |
| `@CostEach`{:.language-java .highlight} | on a parameter: the cost multiplies by its items (a list's size, a comma-separated text's parts, a number) | – |
| `@Importance(Priority.OPTIONAL)`{:.language-java .highlight} | how important its calls are: the [priority](/steward/usage/spend/priorities/) they run at | `Priority.NORMAL` |
| `@Pages(param = "page", atMost = 5, until = LastResultsPage.class)`{:.language-java .highlight} | it comes a page at a time, until your class says the response was the last; `expect = SeasonSaved.class`: how many pages your class expects a call to take (empty: not known), counted before what Steward has learnt or `atMost` | one page |
| `@StaleAfter("6h")`{:.language-java .highlight} | how long after it's fetched its data goes stale and it's due again: a duration or `forever` | always due |
| `@StaleOn(GameFinished.class)`{:.language-java .highlight} | the [actions](/steward/usage/plan/work/#actions) it goes stale on; `now = true`: fetched straight away | never by an action |
| `@Describe(what, why, group)`{:.language-java .highlight} | how its calls read in [lists of calls](/steward/usage/plan/plans/#breakdown) | its name and values |
| `@Spends("scores-api")`{:.language-java .highlight} | on the interface: the [allowance](/steward/configuration/allowances/) its calls spend | – (required) |

<div class="code-tabs-end"></div>

#### Implement It

Implement it with your own class, sending each request through a Java HttpClient. Steward wraps the client, so
every request, `sendAsync` too, is counted from the API's own numbers:

```java
class HttpScoresApi implements ScoresApi {
    private static final String BASE = "https://api.football-scores.example";
    private final HttpClient http;
    private final JsonMapper json;

    HttpScoresApi(HttpClient http, JsonMapper json) {
        this.http = http;
        this.json = json;
    }

    public List<Fixture> fixtures(String league) { return getList("/fixtures/" + league, Fixture.class); }
    public Results results(String league, int page) { return get("/results/" + league + "?page=" + page, Results.class); }
    public Squad squad(long id) { return get("/teams/" + id + "/squad", Squad.class); }
    public EventOdds odds(String event, List<String> markets, List<String> regions) {
        return get("/odds/" + event + "?markets=" + String.join(",", markets)
                + "&regions=" + String.join(",", regions), EventOdds.class);
    }
    public Live live(long id) { return get("/matches/" + id + "/live", Live.class); }
    public Stats stats(long id) { return get("/matches/" + id + "/stats", Stats.class); }
    public MatchEvent event(long id, int n) { return get("/matches/" + id + "/events/" + n, MatchEvent.class); }
    private <T> T get(String path, Class<T> type) { return json.readValue(send(path), type); }

    private <T> List<T> getList(String path, Class<T> type) {
        return json.readValue(send(path), json.getTypeFactory().constructCollectionType(List.class, type));
    }

    private String send(String path) {
        HttpRequest request = HttpRequest.newBuilder(URI.create(BASE + path)).build();
        try {
            return http.send(request, BodyHandlers.ofString()).body();
        } catch (IOException | InterruptedException e) {
            throw new IllegalStateException(e);
        }
    }
}
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

#### Register It

Two things are wrapped by Steward: the Java HttpClient your class sends requests through, so each request is counted
from the API's response, and your class, so Steward knows which endpoint each call is.

<div class="tabs-begin"></div>

##### In Spring Boot

Make your class a bean, giving it a wrapped HttpClient. Steward wraps the bean too, so the `ScoresApi` your code is
given is Steward's:

<div class="code-tabs-begin"></div>

```java
@Bean
ScoresApi scoresApi(Steward steward, JsonMapper json) {
    HttpClient http = new AllowanceHttpClient(HttpClient.newHttpClient(), steward, "scores-api", 1);   // counts each request
    return new HttpScoresApi(http, json);
}
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

##### Arguments

In the order `new AllowanceHttpClient(...)` takes them:

| # | Argument | What it is | Required |
|---|---|---|---|
| 1 | `client` | the Java HttpClient to wrap | yes |
| 2 | `steward` | the `Steward` that keeps the count ([Allowances](/steward/configuration/allowances/)) | yes |
| 3 | `resource` | the allowance its requests spend (`"scores-api"`) | yes |
| 4 | `cost` | what a request costs until the API's response says; an endpoint's own `@Cost`{:.language-java .highlight} comes first | yes |

<div class="code-tabs-end"></div>

##### Without Spring Boot

Create `StewardEndpoints` once, wrap the HttpClient, then register your class and use what it returns:

<div class="code-tabs-begin"></div>

```java
StewardEndpoints endpoints = new StewardEndpoints(steward);                                                    // once, for every API
HttpClient http = new AllowanceHttpClient(HttpClient.newHttpClient(), steward, "scores-api", 1);   // counts each request
ScoresApi scoresApi = endpoints.register(ScoresApi.class, new HttpScoresApi(http, json));      // use this, not your class
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

##### Arguments

In the order `new AllowanceHttpClient(...)` takes them:

| # | Argument | What it is | Required |
|---|---|---|---|
| 1 | `client` | the Java HttpClient to wrap | yes |
| 2 | `steward` | the `Steward` that keeps the count ([Allowances](/steward/configuration/allowances/)) | yes |
| 3 | `resource` | the allowance its requests spend (`"scores-api"`) | yes |
| 4 | `cost` | what a request costs until the API's response says; an endpoint's own `@Cost`{:.language-java .highlight} comes first | yes |

<div class="code-tabs-end"></div>

Your app needs Spring's `spring-tx` library (for saving with the fetch), but not Spring Boot or Spring's web library.

<div class="tabs-end"></div>

#### Call It

```java
List<Fixture> fixtures = scoresApi.fixtures("PL");
EventOdds odds = scoresApi.odds("ev-123", List.of("h2h"), List.of("uk"));
MatchEvent event = scoresApi.event(9001, 3);
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

### Vendor SDK

#### Define Endpoints

First, define the interface. It's the same as the HTTP interface, but without Spring's request annotations. Mark it
with `@Spends`:

<div class="code-tabs-begin"></div>

```java
@Spends("scores-api")
public interface ScoresApi {

    @StaleAfter("6h")
    List<Fixture> fixtures(String league);

    @Pages(param = "page", atMost = 5, until = LastResultsPage.class)
    @Importance(Priority.OPTIONAL)
    @StaleAfter("forever")
    Results results(String league, int page);

    @StaleAfter("1d")
    Squad squad(long id);

    @Cost(1)
    @CountFrom(UsageShown.class)                        // the SDK's result says what's remaining: follow it
    @StaleAfter("10m")
    EventOdds odds(String event, @CostEach List<String> markets, @CostEach List<String> regions);

    Live live(long id);

    Stats stats(long id);

    MatchEvent event(long id, int n);
}
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

#### Annotations

| Annotation | What it says | Default |
|---|---|---|
| `@Cost(1)`{:.language-java .highlight} | what one call costs, before it's sent; on the interface, every method without its own ([any rule](/steward/usage/plan/each-calls-values/)) | learnt from the API's headers; 1 until then |
| `@CostEach`{:.language-java .highlight} | on a parameter: the cost multiplies by its items (a list's size, a comma-separated text's parts, a number) | – |
| `@CountFrom(UsageShown.class)`{:.language-java .highlight} | your class reads the API's remaining count from a response, so Steward's count follows it (only if the SDK shows it) | Steward counts each call at its `@Cost`{:.language-java .highlight} |
| `@Importance(Priority.OPTIONAL)`{:.language-java .highlight} | how important its calls are: the [priority](/steward/usage/spend/priorities/) they run at | `Priority.NORMAL` |
| `@Pages(param = "page", atMost = 5, until = LastResultsPage.class)`{:.language-java .highlight} | it comes a page at a time, until your class says the response was the last; `expect = SeasonSaved.class`: how many pages your class expects a call to take (empty: not known), counted before what Steward has learnt or `atMost` | one page |
| `@StaleAfter("6h")`{:.language-java .highlight} | how long after it's fetched its data goes stale and it's due again: a duration or `forever` | always due |
| `@StaleOn(GameFinished.class)`{:.language-java .highlight} | the [actions](/steward/usage/plan/work/#actions) it goes stale on; `now = true`: fetched straight away | never by an action |
| `@Describe(what, why, group)`{:.language-java .highlight} | how its calls read in [lists of calls](/steward/usage/plan/plans/#breakdown) | its name and values |
| `@Spends("scores-api")`{:.language-java .highlight} | on the interface: the [allowance](/steward/configuration/allowances/) its calls spend | – (required) |

<div class="code-tabs-end"></div>

An SDK sends each request itself and gives you back only the result, so Steward never sees the API's usage headers.
It counts each call at the endpoint's `@Cost` instead (1 if there's none). If the SDK's results do include the API's
count, such as a `usage()` with what's remaining, point `@CountFrom` at it (as on `odds` above), and Steward's count
follows the API's.

#### Implement It

Implement it with your own class, calling the SDK:

```java
class SdkScoresApi implements ScoresApi {
    private final ScoresSdk sdk;                           // stands in for the API's own SDK

    SdkScoresApi(ScoresSdk sdk) { this.sdk = sdk; }

    public List<Fixture> fixtures(String league) { return sdk.fixtures(league); }
    public Results results(String league, int page) { return sdk.results(league, page); }
    public Squad squad(long id) { return sdk.squad(id); }
    public EventOdds odds(String event, List<String> markets, List<String> regions) { return sdk.odds(event, markets, regions); }
    public Live live(long id) { return sdk.live(id); }
    public Stats stats(long id) { return sdk.stats(id); }
    public MatchEvent event(long id, int n) { return sdk.event(id, n); }
}
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

#### Register It

<div class="tabs-begin"></div>

##### In Spring Boot

Make your class a bean. Steward wraps it, so the `ScoresApi` your code is given is Steward's:

```java
@Bean
ScoresApi scoresApi(ScoresSdk sdk) {
    return new SdkScoresApi(sdk);
}
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

##### Without Spring Boot

Create `StewardEndpoints` once, then register your class and use what it returns:

```java
StewardEndpoints endpoints = new StewardEndpoints(steward);                                                    // once, for every API
ScoresApi scoresApi = endpoints.register(ScoresApi.class, new SdkScoresApi(new ScoresSdk()));  // use this, not your class
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

Your app needs Spring's `spring-tx` library, but not Spring Boot.

<div class="tabs-end"></div>

#### Call It

```java
List<Fixture> fixtures = scoresApi.fixtures("PL");
EventOdds odds = scoresApi.odds("ev-123", List.of("h2h"), List.of("uk"));
MatchEvent event = scoresApi.event(9001, 3);
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

For a one-off call you don't want to define, `steward.call` checks and counts it:

```java
EventOdds odds = steward.call("scores-api").cost(2).importance(Priority.OPTIONAL).run(() -> sdk.odds("ev-1", markets, regions));
List<Fixture> found = steward.call("scores-api").costAtMost(1)
        .run(() -> sdk.search("Arsenal"), r -> r.isEmpty() ? 0 : 1);     // the cost from the response: nothing when empty
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

In Spring Boot, `@Spends(value = "scores-api", cost = 2)` on a bean's method does the same (`@Spends("scores-api")`
for 1).

<div class="tabs-end"></div>
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/configuration/">&larr; Configuration</a>
<a href="/steward/configuration/allowances/">Allowances &rarr;</a>
</nav>
