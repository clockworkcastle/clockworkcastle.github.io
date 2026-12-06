---
title: 'Declare an allowance'
permalink: /steward/set-up/declare-an-allowance/
nav_order: 1
parent: 'Set up'
grand_parent: 'Steward'
---

# Declare an allowance

{% raw %}
One per API: its name, its limit and how often the limit starts again. Declare it in `application.yaml` or as a
class, whichever you prefer; both give the same allowance.

### In application.yaml

The simplest way, with no code (Spring Boot only):

```yaml
steward:
  allowances:
    scores-api:                  # its name, used everywhere else
      label: Football Scores API
      limit: 1000                # a day: the fallback until the API says its own
      period: day                # starts again at midnight UTC
      reserve: 50                # only essential work may spend these
      headers: x-ratelimit       # where its answers say what's left
```

### As a class

The same allowance as a bean. Use a class when an option needs code: a usage check that asks the API what's left,
or `usedUp` ([Configuration](/steward/reference/configuration/)), or [without Spring](/steward/set-up/without-spring/):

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

Declaring the same name both ways stops the app at start-up. Every option, both ways, is in
[Configuration](/steward/reference/configuration/).

### Usage headers

Many APIs say in every answer how much is left, in its HTTP headers. Steward reads them, so its count matches the
API's. Check your API's documentation for which it sends:

- **`Headers.X_RATELIMIT`** – `X-RateLimit-Remaining`, `-Limit`, `-Reset`. A convention many APIs follow (GitHub's,
  for one), not a formal standard.
- **`Headers.IETF_STRUCTURED`** – `RateLimit: "default";r=15;t=23`, the IETF's draft standard in its current form.
- **`Headers.IETF`** – `RateLimit-Remaining`, `-Limit`, `-Reset`, the draft's earlier form.
- **`Headers.left(...)`** – its own names (below).
- **`Headers.NONE`** (default) – nothing: Steward counts each call itself.

Name the headers for the **day's or month's** allowance, not a per-minute limit's ([Rate limits](/steward/rate-limits/)).

### Its own header names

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

### Not in a header

Some APIs say what's left in the answer's body instead. The interceptor can't see the body, so pass the numbers on
yourself; Steward treats them exactly like headers:

```java
Fixtures f = scores.get().uri("/fixtures/{league}", "PL").retrieve().body(Fixtures.class);
steward.said("scores-api", f.rateLimit().remaining(), f.rateLimit().limit(), f.rateLimit().resetsAt());
```

An API that says nothing in its answers can still have a usage endpoint ([Configuration](/steward/reference/configuration/)), or
Steward counts the calls itself.
{% endraw %}
