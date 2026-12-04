---
title: 'Set up'
permalink: /steward/set-up/
nav_order: 3
parent: 'Steward'
---

# Set up

{% raw %}
Two steps: tell Steward about the API's allowance, then connect your HTTP client.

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

### 2. Connect your HTTP client

Steward watches the calls **your app makes** to the API (not calls coming in to your app). Add it to your
`RestClient` once; every request is then checked before it's sent, and every answer is read after:

```java
RestClient scores = restClientBuilder
        .requestInterceptor(new AllowanceInterceptor(steward, "scores-api", 1))   // 1 call each
        .build();

scores.get().uri("/fixtures/{league}", "PL").retrieve().body(Fixtures.class);   // checked, sent, counted
```

Not using `RestClient`? See [Other clients and resources](/steward/other-clients-and-resources/). (Steward 0.1 called this
`StewardGuard`; that name still works until 1.0.)

### Where "left" comes from

**If the API sends usage headers** (the example does), every answer says what's left, and Steward reads it for
free. Whatever the API decided to charge for that call (an empty answer, a free endpoint), its own number is what
Steward keeps. So after each call, Steward's count is the API's.

**If it doesn't**, Steward counts each call itself, from the declared cost and `charges()`. That's a guess at how
the API counts, and it can drift ([When the count can drift](#when-the-count-can-drift)).

**The usage check** (`usage()`, the example's `GET /usage`) puts it right. Steward asks it at start-up when it
doesn't know, when the API refuses a call, and again when the API's own number is older than `recheckAfter()` (15
minutes), just before it decides something: a call, an estimate, how many more fit, whether optional work is
affordable, a plan. Never while the app is quiet, never for a plain read (`now`, `all`, `available`), and never while
answers keep bringing the API's number. If the API bills past its free amount rather than refusing, make
`recheckAfter()` a minute or two, as long as its usage check is free.

The limit works the same way: the one you declare is the fallback until the API says its own (in its headers, or
its usage check). Buy a bigger plan, and Steward follows the API.

### When a call is refused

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
{% endraw %}
