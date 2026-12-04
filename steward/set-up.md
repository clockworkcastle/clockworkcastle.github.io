---
title: 'Set up'
permalink: /steward/set-up/
nav_order: 3
parent: 'Steward'
---

# Set up

{% raw %}
### 1. Declare an allowance

One bean per API (or other limited resource):

```java
@Component
class ScoresAllowance implements Allowance {
    public String resource() { return "scores-api"; }
    public String label()    { return "Football Scores API"; }
    public long limit()      { return 1000; }                  // a day
    public Period period()   { return Period.DAY; }            // starts again at midnight UTC
    public long reserve()    { return 50; }                    // only essential work may spend these
    public Headers headers() { return Headers.X_RATELIMIT; }   // where its answers say what's left
}
```

`headers()` says where the API's answers report what's left:

| Declare | The API sends |
|---|---|
| `Headers.X_RATELIMIT` | `X-RateLimit-Remaining`, `-Limit`, `-Reset` |
| `Headers.IETF_STRUCTURED` | `RateLimit: "default";r=15;t=23` (the IETF's current draft) |
| `Headers.IETF` | `RateLimit-Remaining`, `-Limit`, `-Reset` (earlier drafts) |
| `Headers.left("x-calls-left").withCost("x-call-cost")` | its own names |
| `Headers.NONE` (default) | nothing: Steward counts each call |

Name the headers for the **day's or month's** allowance, not a per-minute limit's.

### 2. Guard your HTTP client

Once. Every request is then checked before it's sent, and every answer is read after:

```java
RestClient scores = restClientBuilder
        .requestInterceptor(new StewardGuard(steward, "scores-api", 1))   // 1 call each
        .build();

scores.get().uri("/fixtures/{league}", "PL").retrieve().body(Fixtures.class);   // checked, sent, counted
```

Another kind of client? Wrap the call: `steward.spend("scores-api", 1, () -> client.fixtures("PL"))`.

A refused call throws `Steward.Refused` before anything is sent. In Spring MVC, turn it into a `503` with an
`@ExceptionHandler`:

```
1 calls needed, 0 left (50 kept spare) until it resets
```

### Without Spring Boot

```java
AllowanceRepository saved = new AllowanceRepository(JdbcClient.create(dataSource));   // any database
saved.createTable();
Steward steward = new Steward(List.of(new ScoresAllowance()), saved);
```
{% endraw %}
