---
title: 'Set up'
permalink: /steward/set-up/
nav_order: 2
parent: 'Steward'
---

# Set up

{% raw %}
Three steps, using the football app from [Example](/steward/#example):

1. **[Declare an allowance](/steward/set-up/#1-declare-an-allowance)** – tell Steward about the API's limit.
2. **[Connect your HTTP client](/steward/set-up/#2-connect-your-http-client)** – every call is then checked and counted.
3. **[Handle a refused call](/steward/set-up/#3-handle-a-refused-call)** – what your app does when there isn't enough left.

For anything that isn't a `RestClient` (another client, a database, an AI model), see [Other clients](/steward/set-up/#other-clients).
Every option is in [Configuration](/steward/configuration/).

### 1. Declare an allowance

One per API, as a bean:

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

#### Usage headers

Many APIs say in every answer how much is left, in its HTTP headers. Steward reads them, so its count matches the
API's. Check your API's documentation for which it sends:

- **`Headers.X_RATELIMIT`** – `X-RateLimit-Remaining`, `-Limit`, `-Reset`. A convention many APIs follow (GitHub's,
  for one), not a formal standard.
- **`Headers.IETF_STRUCTURED`** – `RateLimit: "default";r=15;t=23`, the IETF's draft standard in its current form.
- **`Headers.IETF`** – `RateLimit-Remaining`, `-Limit`, `-Reset`, the draft's earlier form.
- **`Headers.left(...)`** – its own names (below).
- **`Headers.NONE`** (default) – nothing: Steward counts each call itself.

Name the headers for the **day's or month's** allowance, not a per-minute limit's ([Rate limits](/steward/rate-limits/)).

#### Its own header names

Name each one it sends; every part is optional:

```java
public Headers headers() {
    return Headers.left("x-calls-left")                                   // what's left
            .withLimit("x-calls-limit")                                   // the limit
            .withUsed("x-calls-used")                                     // or what's used: limit = left + used
            .withReset("x-calls-reset", Headers.Reset.EPOCH_SECONDS)      // when it starts again
            .withCost("x-call-cost");                                     // what this one call cost
}
```

`Headers.Reset` is `EPOCH_SECONDS`, `SECONDS_FROM_NOW` or `ISO_8601`. An API that reports what's left and used, but
not the limit (The Odds API), names both: the limit is the two added up.

#### Not in a header

Some APIs say what's left in the answer's body instead. The interceptor can't see the body, so pass the numbers on
yourself; Steward treats them exactly like headers:

```java
Fixtures f = scores.get().uri("/fixtures/{league}", "PL").retrieve().body(Fixtures.class);
steward.said("scores-api", f.rateLimit().remaining(), f.rateLimit().limit(), f.rateLimit().resetsAt());
```

An API that says nothing in its answers can still have a usage endpoint ([Configuration](/steward/configuration/)), or
Steward counts the calls itself.

### 2. Connect your HTTP client

Add Steward to your `RestClient` once. It watches the calls **your app makes** (not calls coming in to it): every
request is checked before it's sent, and every answer is read after.

```java
RestClient scores = restClientBuilder
        .requestInterceptor(new AllowanceInterceptor(steward, "scores-api", 1))   // 1 call each
        .build();

scores.get().uri("/fixtures/{league}", "PL").retrieve().body(Fixtures.class);   // checked, sent, counted
```

Using Java's own `HttpClient`, or another client? See [Other clients](/steward/set-up/#other-clients). (Steward 0.1 called this
`StewardGuard`; that name still works until 1.0.)

### 3. Handle a refused call

A refused call throws `Steward.Refused` (an `IllegalStateException`) where your code made it, before anything is
sent. Its message says why, and `retryAfter()` says when it could go (the reset, or the next free slot):

```
1 call needed, 0 left (50 kept spare) until it resets
```

- **In a web request** – nothing to write. Steward answers `503 Service Unavailable`, with the reason as a Problem
  Detail (RFC 9457) and a `Retry-After`, so the page can show it. A handler of your own for `Steward.Refused` (or
  `IllegalStateException`) wins.
- **In a background job** – catch it, and log it or try again after `retryAfter()`.

```
HTTP/1.1 503 Service Unavailable
Retry-After: 3600
Content-Type: application/problem+json

{"type": "about:blank", "title": "Service Unavailable", "status": 503, "detail": "1 call needed, 0 left (50 kept spare) until it resets"}
```

### Other clients

Anything that isn't a `RestClient`:

- **Java's own `HttpClient`** (`java.net.http`) – wrap it once. It's still an `HttpClient`, and every request is
  checked and counted, `sendAsync` too.
- **Any other client** (a vendor's SDK, `WebClient`, Jersey, OkHttp) – wrap each call in `spend`.

```java
HttpClient scores = new AllowanceHttpClient(HttpClient.newHttpClient(), steward, "scores-api", 1);   // 1 call each
scores.send(request, BodyHandlers.ofString());                            // checked, sent, counted

Fixtures f = steward.spend("scores-api", 1, () -> sdk.fixtures("PL"));    // GET /fixtures/PL: checked, run, counted
```

### Any method: @Spends

Put `@Spends` on a Spring bean's method, and every call to it is checked and counted, as the HTTP client is. It works
on a repository, an email sender, an AI client. A call that throws spends nothing.

```java
@Spends(resource = "scores-api", cost = 1)
public Fixtures fixtures(String league) { ... }
```

### Databases, AI tokens and more

Anything with a limit and a period fits: a free database plan's reads, an AI model's tokens a month, emails a day,
even money ("£10 a month", in pence). The limit can be the provider's, or one you set yourself on something that has
none. Here, a free database plan that allows 50,000 row reads a day:

```java
@Component
class DatabaseAllowance implements Allowance {
    public String resource() { return "football-db"; }
    public String label()  { return "Free database plan"; }
    public String unit()   { return "reads"; }
    public long limit()    { return 50_000; }
    public Period period() { return Period.DAY; }
}

List<Result> results = steward.spend("football-db", 100, () -> repo.results(team), List::size);   // the rows read
```

The cost can come from the answer, as here: at most 100 is checked before it runs, and the rows read are counted.
Priorities, actions, learnt costs and caching all work the same as for an API.

### Without Spring

In plain Java, Dropwizard, Quarkus or any other Java app, create the `Steward` yourself and keep it for the app's
life:

```java
JdbcAllowanceStore saved = new JdbcAllowanceStore(dataSource);   // any DataSource, or new MemoryAllowanceStore()
saved.createTable();                                              // its two tables, if they aren't there
Steward steward = new Steward(List.of(new ScoresAllowance()), saved);

HttpClient scores = new AllowanceHttpClient(HttpClient.newHttpClient(), steward, "scores-api", 1);
```

Your allowance is the same class as in step 1, without `@Component`, and everything in
[Using Steward](/steward/using-steward/) works the same. Only Spring Boot apps get:

- **Allowances in `application.yaml`**
- **`@Spends`**
- **The 503** for a refused call
- **The Actuator endpoint**

Metrics work with any Micrometer registry ([Metrics](/steward/monitoring/#metrics)).
{% endraw %}
