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
    public long limit()      { return 1000; }                  // a day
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
| `Headers.NONE` (default) | nothing: Steward counts each call itself |

Name the headers for the **day's or month's** allowance, not a per-minute limit's ([Rate limits](/steward/rate-limits/)).

### 2. Connect your HTTP client

Steward watches the calls **your app makes** to the API (not calls coming in to your app). Add it to your
`RestClient` once; every request is then checked before it's sent, and every answer is read after:

```java
RestClient scores = restClientBuilder
        .requestInterceptor(new StewardGuard(steward, "scores-api", 1))   // 1 call each
        .build();

scores.get().uri("/fixtures/{league}", "PL").retrieve().body(Fixtures.class);   // checked, sent, counted
```

Not using `RestClient`? See [Other clients and resources](/steward/other-clients-and-resources/).

### Where "left" comes from

Steward doesn't have to ask the API what's left: every answer already says so, in its headers, and Steward reads
them for free. So after each call its count is the API's own. It only asks `GET /usage` (with `usage()`,
[Storage](/steward/storage/)) when it hasn't seen an answer to read: at start-up, before the app has made a call.

### When a call is refused

A refused call throws `Steward.Refused` (an `IllegalStateException`) where your code made the call, before anything
is sent. Its message says why:

```
1 calls needed, 0 left (50 kept spare) until it resets
```

What happens next is up to your app, as with any exception:

- **In a web request**, Spring answers `500` unless you say otherwise. Turn it into a `503` with the message, so
  the page can show it:

  ```java
  @RestControllerAdvice
  class Errors {
      @ExceptionHandler(Steward.Refused.class)
      ProblemDetail refused(Steward.Refused e) {
          return ProblemDetail.forStatusAndDetail(HttpStatus.SERVICE_UNAVAILABLE, e.getMessage());
      }
  }
  ```

  Quartermaster does this for you: every `IllegalStateException` becomes a `503` with its message.
- **In a background job**, catch it, and log it or try again after the reset.
{% endraw %}
