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
to write down ([Fetching](/steward/fetching/)). Where you can't, such as with a vendor's SDK, its calls are checked and counted,
but nothing more.

<div class="tabs-begin"></div>

### HTTP Interface

##### Define The API's Endpoints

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

###### Annotations

| Annotation | From | What it says | Default |
|---|---|---|---|
| `@Cost("1")`{:.language-java .highlight}, `@Cost("#markets.size() * #regions.size()")`{:.language-java .highlight} | Steward | what one call costs: a number, or worked out from its arguments before it's sent (`#markets` is its `markets` parameter) | learnt from the API's headers; 1 until then |
| `@DeleteExchange`{:.language-java .highlight}, `@PatchExchange`{:.language-java .highlight}, `@PostExchange`{:.language-java .highlight}, `@PutExchange`{:.language-java .highlight} | Spring | the same as `@GetExchange`{:.language-java .highlight}, for DELETE, PATCH, POST and PUT | – |
| `@GetExchange("/fixtures/{league}")`{:.language-java .highlight} | Spring | send a GET request to this path | – |
| `@HttpExchange`{:.language-java .highlight} | Spring | on the interface: it's an HTTP client; with a path, the start every method's path shares | – |
| `@Importance(Priority.OPTIONAL)`{:.language-java .highlight} | Steward | how important its calls are: the [priority](/steward/usage/priorities/) they run at | the caller's, else `NORMAL` |
| `@Pages(param = "page", atMost = 5, until = "…")`{:.language-java .highlight} | Steward | it comes a page at a time, until the response says it's the last | one page |
| `@PathVariable`{:.language-java .highlight} | Spring | this parameter fills `{league}` in the path | – |
| `@RequestBody`{:.language-java .highlight} | Spring | this parameter is sent as the request's body | – |
| `@RequestHeader("X-Season")`{:.language-java .highlight} | Spring | this parameter is sent as a header | – |
| `@RequestParam`{:.language-java .highlight} | Spring | this parameter is sent in the query: `?page=2` | – |
| `@StaleAfter("6h")`{:.language-java .highlight} | Steward | how long after it's fetched its data goes stale and it's due again: a duration or `forever` | always due |

The rest of Steward's annotations say which calls your app makes (`@ForEach`, `@With`) and where their responses go
(`@SaveWith`), so they name your app's own beans: they're in [Fetching](/steward/fetching/), with the [full list](/steward/fetching/annotations/).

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

`new AllowanceInterceptor(steward, resource, cost)`: the `Steward`, which allowance the calls spend (`"scores-api"`), and
what each costs until the API's headers say (`1`; an endpoint's own `@Cost` or learnt cost comes first).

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

### Vendor SDK

A vendor's SDK is the API's own Java library, from the API's makers (such as Stripe's or AWS's). Use this when you'd
rather call that than define the API's endpoints.

With it, Steward only stops calls that won't fit and counts the ones that do. Everything in [Usage](/steward/usage/) still
works (priorities, pace, plans from [actions](/steward/usage/actions/) you describe), but it can't skip a call whose data isn't stale yet,
save responses for you, or plan from the endpoints themselves: for those, use the HTTP Interface tab.

##### Define The API's Endpoints

You never see the SDK's HTTP requests, so Steward can't watch them. Instead, wrap each SDK call you use in
`steward.spend`: it checks the call fits before it runs, and counts it after.

```java
steward.spend(resource, cost, call)
steward.spend(resource, cost, priority, call)      // at this priority, not the caller's
steward.spend(resource, most, call, cost)          // the cost worked out from the response
```

| Argument | What it is | Required |
|---|---|---|
| `resource` | which allowance the call spends (such as `"scores-api"`) | yes |
| `cost` | what the call costs (such as `1`); in the last form, a function working it out from the response (such as nothing for an empty one) | yes |
| `priority` | how important the call is: the [priority](/steward/usage/priorities/) it runs at (such as `Priority.OPTIONAL`) | no: the caller's, else `NORMAL` |
| `most` | the most it may cost, checked before it runs (such as `100`) | yes, in the last form |
| `call` | the SDK call itself, such as `() -> sdk.fixtures("PL")` | yes |

Each endpoint you use, as a method of a class of your own:

```java
class ScoresClient {
    private final Steward steward;
    private final ScoresSdk sdk;                    // the API's own library, not yours or Steward's

    ScoresClient(Steward steward, ScoresSdk sdk) {
        this.steward = steward;
        this.sdk = sdk;
    }

    List<Fixture> fixtures(String league) {
        return steward.spend("scores-api", 1, () -> sdk.fixtures(league));
    }

    Results results(String league, int page) {                      // one page: your own loop for the rest
        return steward.spend("scores-api", 1, Priority.OPTIONAL,     // only while plenty is left
                () -> sdk.results(league, page));
    }

    Squad squad(long id) {
        return steward.spend("scores-api", 1, () -> sdk.squad(id));
    }

    EventOdds odds(String event, List<String> markets, List<String> regions) {
        return steward.spend("scores-api", markets.size() * regions.size(),   // its cost, known before
                () -> sdk.odds(event, markets, regions));
    }

    Live live(long id) {
        return steward.spend("scores-api", 1, () -> sdk.live(id));
    }

    Stats stats(long id) {
        return steward.spend("scores-api", 1, () -> sdk.stats(id));
    }

    MatchEvent event(long id, int n) {
        return steward.spend("scores-api", 1, () -> sdk.event(id, n));
    }
}
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

Cost and importance carry over from the interface. What doesn't: there's no `@StaleAfter`, so every call is sent
(keep your own "fetched at" if you want to skip some), and no `@Pages` (loop over the pages yourself).

A reactive `WebClient` works only with `.block()` inside `spend`, as it counts when the call returns.

##### Register It

<div class="tabs-begin"></div>

###### In Spring Boot

Make it a bean with the `Steward` bean:

```java
@Bean
ScoresClient scoresClient(Steward steward, ScoresSdk sdk) {
    return new ScoresClient(steward, sdk);
}
```

Or mark its methods with `@Spends` instead of wrapping them: the same, counted once per method call, at a fixed cost.
So `odds`, whose cost depends on its arguments, is better with `spend`.

```java
@Service
class ScoresClient {
    private final ScoresSdk sdk;

    ScoresClient(ScoresSdk sdk) {
        this.sdk = sdk;
    }

    @Spends(resource = "scores-api")
    List<Fixture> fixtures(String league) {                          // checked, run, counted
        return sdk.fixtures(league);
    }

    @Spends(resource = "scores-api", priority = Priority.OPTIONAL)
    Results results(String league, int page) {
        return sdk.results(league, page);
    }

    // ... and the same on each other method
}
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

| Annotation | What it sets | Required | Default |
|---|---|---|---|
| `@Spends(cost = 1)`{:.language-java .highlight} | what each call costs | no | 1 |
| `@Spends(priority = Priority.OPTIONAL)`{:.language-java .highlight} | the method's own [priority](/steward/usage/priorities/) | no | the caller's, else `NORMAL` |
| `@Spends(resource = "scores-api")`{:.language-java .highlight} | which allowance the method's calls spend | yes | – |

###### Without Spring Boot

With the `Steward` you created (`@Spends` needs Spring, so it's `spend` here):

```java
ScoresClient scoresClient = new ScoresClient(steward, new ScoresSdk());
```

<div class="tabs-end"></div>

##### Call It

```java
List<Fixture> fixtures = scoresClient.fixtures("PL");              // checked, run, counted
EventOdds odds = scoresClient.odds("ev-123", List.of("h2h"), List.of("uk"));
Live live = scoresClient.live(9001);
```

##### When It Needs Care

`spend` counts a call when the SDK's method returns. That fits most SDKs, where one method is one request. A few need
care:

| The SDK… | What goes wrong | What to do |
|---|---|---|
| is asynchronous (returns a `CompletableFuture` or `Mono`) | counted before the call has happened | wait inside `spend`: `.join()` or `.block()` |
| fetches pages as you go through a list | later pages are fetched after `spend` returns, and aren't counted | go through the list inside `spend`, or wrap each page |
| retries failed calls, or makes several requests per method | counted once; the API counts each | give the real cost, or turn its retries off |
| hides the API's usage numbers | Steward can't correct its count from them, so it can drift | pass them to `steward.said(...)` if it shows them, or give the allowance a [usage endpoint](/steward/apis/allowances/usage-headers/#not-in-a-header) |

### Java's HttpClient

For Java's own `HttpClient`, in an app that doesn't want Spring's jars at all.

With it, Steward only stops calls that won't fit and counts the ones that do. Everything in [Usage](/steward/usage/) still
works (priorities, pace, plans from [actions](/steward/usage/actions/) you describe), but it can't skip a call whose data isn't stale yet,
save responses for you, or plan from the endpoints themselves: for those, use the HTTP Interface tab.

##### Define The API's Endpoints

Each endpoint you use, as a method of a class of your own:

```java
class ScoresClient {
    private static final String BASE = "https://api.football-scores.example";
    private final HttpClient http;
    private final JsonMapper json;

    ScoresClient(HttpClient http, JsonMapper json) {
        this.http = http;
        this.json = json;
    }

    List<Fixture> fixtures(String league) {
        return get("/fixtures/" + league, new TypeReference<>() {});
    }

    Results results(String league, int page) {                      // one page: your own loop for the rest
        return Steward.at(Priority.OPTIONAL,                         // only while plenty is left
                () -> get("/results/" + league + "?page=" + page, new TypeReference<>() {}));
    }

    Squad squad(long id) {
        return get("/teams/" + id + "/squad", new TypeReference<>() {});
    }

    EventOdds odds(String event, List<String> markets, List<String> regions) {   // checked at 1, the headers say more
        return get("/odds/" + event + "?markets=" + String.join(",", markets)
                + "&regions=" + String.join(",", regions), new TypeReference<>() {});
    }

    Live live(long id) {
        return get("/matches/" + id + "/live", new TypeReference<>() {});
    }

    Stats stats(long id) {
        return get("/matches/" + id + "/stats", new TypeReference<>() {});
    }

    MatchEvent event(long id, int n) {
        return get("/matches/" + id + "/events/" + n, new TypeReference<>() {});
    }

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

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

Importance carries over from the interface, with `Steward.at`. What doesn't: there's no `@StaleAfter`, so every call
is sent; no `@Pages` (loop over the pages yourself); and each request is checked at the one cost the client was given,
so `odds`, whose cost depends on its arguments, is put right by the API's headers only after it's sent.

##### Register It

Give it Java's `HttpClient` wrapped by Steward. Wrapped once, it's still an `HttpClient`, and every request is checked
and counted, `sendAsync` too, at the cost you give (1 here); the API's headers correct the count after each call.

```java
new AllowanceHttpClient(client, steward, resource, cost)
```

| Argument | What it is | Required |
|---|---|---|
| `client` | the `HttpClient` it wraps | yes |
| `steward` | the `Steward` (in Spring Boot, the bean) | yes |
| `resource` | which allowance the requests spend (such as `"scores-api"`) | yes |
| `cost` | what each request costs, until the API's headers say (such as `1`) | yes |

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

##### Call It

```java
List<Fixture> fixtures = scoresClient.fixtures("PL");              // checked, sent, counted
EventOdds odds = scoresClient.odds("ev-123", List.of("h2h"), List.of("uk"));
Live live = scoresClient.live(9001);
```

<div class="tabs-end"></div>
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/apis/">&larr; APIs</a>
<a href="/steward/apis/api-keys/">API Keys &rarr;</a>
</nav>
