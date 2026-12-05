---
title: 'Set up'
permalink: /steward/set-up/
nav_order: 2
parent: 'Steward'
---

# Set up

{% raw %}
Three steps: tell Steward about the API's allowance, connect your HTTP client, and handle the odd refused call.
For anything that isn't a `RestClient` (another client, a database, an AI model), see [Other clients](/steward/set-up/#other-clients)
below. Every option is in [Configuration](/steward/configuration/).

### The example: a football app

From here on, every example is one football app using a made-up **Football Scores API**: 1,000 calls a day, free. Its
answers carry `X-RateLimit-*` headers saying what's left. Football is only there for concrete numbers: swap in your
own API (weather, maps, an AI model) and everything works the same.

| Endpoint | Gives | Costs | The app keeps it |
|---|---|---|---|
| `GET /fixtures/{league}` | this week's fixtures | 1 call | in a cache, for an hour |
| `GET /results/{league}?season=&page=` | a season's results, a page at a time | 1 call a page | in its own table: a past season never changes |
| `GET /teams/{id}/squad` | a team's players | 1 call | in a cache, for a week |
| `GET /matches/{id}/live` | a live match's score and minute | 1 call | not kept: it's live |
| `GET /matches/{id}/stats` | a live match's stats | 1 call | not kept |
| `GET /matches/{id}/events/{n}` | a goal, card or substitution's details | 1 call each | not kept |
| `GET /usage` | calls left today | free | Steward reads it |

Following a live match refreshes `/live` and `/stats` every 2 minutes: 2 calls a refresh, plus 1 for each goal, card
or substitution.

### 1. Declare an allowance

One bean per API:

```java
@Component
class ScoresAllowance implements Allowance {
    public String resource() { return "scores-api"; }          // its name, used everywhere else
    public String label()    { return "Football Scores API"; }
    public long limit()      { return 1000; }                  // a day: the fallback until the API says its own
    public Period period()   { return Period.DAY; }            // starts again at midnight UTC
    public long reserve()    { return 50; }                    // only essential work may spend these
    public Headers headers() { return Headers.X_RATELIMIT; }   // where its answers say what's left
}
```

**`headers()`:** many APIs say in every answer how many calls you have left, in its HTTP headers. Steward reads
them, so its count matches the API's. There are two common sets of names:

- `X-RateLimit-*`: a convention many APIs follow (GitHub's API, for one). Not a formal standard.
- `RateLimit`: the IETF's standard for the same thing, still a draft.

Check your API's documentation for which it sends:

| Declare | The API sends |
|---|---|
| `Headers.X_RATELIMIT` | `X-RateLimit-Remaining`, `-Limit`, `-Reset` |
| `Headers.IETF_STRUCTURED` | `RateLimit: "default";r=15;t=23` (the IETF draft's current form) |
| `Headers.IETF` | `RateLimit-Remaining`, `-Limit`, `-Reset` (the draft's earlier form) |
| `Headers.left("x-calls-left").withCost("x-call-cost")` | its own names |
| `Headers.left("x-requests-remaining").withUsed("x-requests-used")` | what's left and used, not the limit: the limit is the two added up (The Odds API) |
| `Headers.NONE` (default) | nothing: Steward counts each call itself |

Name the headers for the **day's or month's** allowance, not a per-minute limit's ([Rate limits](/steward/rate-limits/)).

**Its own header names.** Name each one it sends; every part is optional:

```java
public Headers headers() {
    return Headers.left("x-calls-left")                                   // what's left
            .withLimit("x-calls-limit")                                   // the limit
            .withUsed("x-calls-used")                                     // or what's used: limit = left + used
            .withReset("x-calls-reset", Headers.Reset.EPOCH_SECONDS)      // when it starts again
            .withCost("x-call-cost");                                     // what this one call cost
}
```

`Headers.Reset` is `EPOCH_SECONDS`, `SECONDS_FROM_NOW` or `ISO_8601`.

**Not in a header.** Some APIs say what's left in the answer's body instead. The interceptor can't see the body, so
pass the numbers on yourself; Steward treats them exactly like headers:

```java
Fixtures f = scores.get().uri("/fixtures/{league}", "PL").retrieve().body(Fixtures.class);
steward.said("scores-api", f.rateLimit().remaining(), f.rateLimit().limit(), f.rateLimit().resetsAt());
```

An API that says nothing in its answers can still have a usage endpoint ([Configuration](/steward/configuration/)), or
Steward counts the calls itself.

### 2. Connect your HTTP client

Steward watches the calls **your app makes** to the API (not calls coming in to your app). Add it to your
`RestClient` once; every request is then checked before it's sent, and every answer is read after:

```java
RestClient scores = restClientBuilder
        .requestInterceptor(new AllowanceInterceptor(steward, "scores-api", 1))   // 1 call each
        .build();

scores.get().uri("/fixtures/{league}", "PL").retrieve().body(Fixtures.class);   // checked, sent, counted
```

Using Java's own `HttpClient`, or another client? See [Other clients](/steward/set-up/#other-clients). (Steward 0.1 called this
`StewardGuard`; that name still works until 1.0.)

### 3. Handle a refused call

A refused call throws `Steward.Refused` (an `IllegalStateException`) where your code made the call, before anything
is sent. Its message says why, and `retryAfter()` says when it could go (the reset, or the next free slot):

```
1 calls needed, 0 left (50 kept spare) until it resets
```

- **In a web request**, nothing to write: Steward answers `503 Service Unavailable`, with the reason as a Problem
  Detail (RFC 9457) and a `Retry-After`, so the page can show it:

  ```
  HTTP/1.1 503 Service Unavailable
  Retry-After: 3600
  Content-Type: application/problem+json

  {"type": "about:blank", "title": "Service Unavailable", "status": 503, "detail": "1 calls needed, 0 left (50 kept spare) until it resets"}
  ```

  It's a standard `@RestControllerAdvice` that Steward adds in web apps only, after your own: a handler of yours
  for `Steward.Refused` (or `IllegalStateException`) wins.
- **In a background job**, catch it, and log it or try again after `retryAfter()`.

### Other clients

**Java's own `HttpClient`** (`java.net.http`): wrap it once. It's still an `HttpClient`, and every request is
checked and counted as with `RestClient`, `sendAsync` too:

```java
HttpClient scores = new AllowanceHttpClient(HttpClient.newHttpClient(), steward, "scores-api", 1);   // 1 call each

scores.send(request, BodyHandlers.ofString());   // checked, sent, counted
```

**Any other client** (a vendor's SDK, `WebClient`, Jersey, OkHttp), wrap each call:

```java
Fixtures f = steward.spend("scores-api", 1, () -> sdk.fixtures("PL"));   // GET /fixtures/PL: checked, run, counted
```

### Any method: @Spends

Or put `@Spends` on a Spring bean's method: every call is checked and counted, as the HTTP client is. It works on a
repository, an email sender, an AI client. A call that throws spends nothing:

```java
@Spends(resource = "scores-api", cost = 1)
public Fixtures fixtures(String league) { ... }
```

### Databases, AI tokens and more

Anything with a limit and a period fits: a free database plan's reads, an AI model's tokens a month, emails a day,
CI minutes, even money ("£10 a month", in pence). The limit can be the provider's, or one you set yourself on
something that has none: then Steward counts it itself. Here, a free database plan that allows 50,000 row reads a
day:

```java
@Component
class DatabaseAllowance implements Allowance {
    public String resource() { return "football-db"; }
    public String label()  { return "Free database plan"; }
    public String unit()   { return "reads"; }
    public long limit()    { return 50_000; }
    public Period period() { return Period.DAY; }
}
```

The cost can come from the answer: here, the rows read (at most 100 checked before it runs).

```java
List<Result> results = steward.spend("football-db", 100, () -> repo.results(team), List::size);
```

Priorities, actions, learnt costs and caching all work the same as for an API.

### Without Spring

In plain Java, Dropwizard, Quarkus or any other Java app, create the `Steward` yourself and keep it for the app's
life. No Spring is needed. Here, a Dropwizard app's database (any `DataSource`), and Java's `HttpClient`:

```java
JdbcAllowanceStore saved = new JdbcAllowanceStore(dataSource);   // or new MemoryAllowanceStore()
saved.createTable();                                              // its two tables, if they aren't there
Steward steward = new Steward(List.of(new ScoresAllowance()), saved);

HttpClient scores = new AllowanceHttpClient(HttpClient.newHttpClient(), steward, "scores-api", 1);
```

Your allowance is the same class as in step 1, without `@Component`. Everything in [Using Steward](/steward/using-steward/)
works the same. Only Spring Boot apps get the extras that come from Spring: allowances in `application.yaml`,
`@Spends`, the 503 for a refused call and the Actuator endpoint. Metrics work with any Micrometer registry
([Metrics](/steward/monitoring/#metrics)).
{% endraw %}
