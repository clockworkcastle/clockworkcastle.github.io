---
title: 'Allowances'
permalink: /steward/set-up/allowances/
nav_order: 1
parent: 'Set up'
grand_parent: 'Steward'
---

# Allowances

{% raw %}
One per API: its name, its limit and how often the limit starts again. Declare it in `application.yaml` or as a
class; both give the same allowance, with the same [options](/steward/set-up/allowances/#every-option).

### In application.yaml

The simplest way, with no code (Spring Boot only). Under `steward.allowances`, by its name:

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

The same allowance as a bean that implements `Allowance`, overriding what it needs:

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

Use a class when you're [not using Spring](/steward/set-up/without-spring/), or for the two options that need code: asking the API
what's left (`usage()`), and which refusals mean it's used up (`usedUp`):

```java
    public Count usage() {                                     // GET /usage: what the API says is left
        Usage u = usageClient.get().uri("/usage").retrieve().body(Usage.class);   // a client without the interceptor
        return new Count(u.left(), u.limit(), u.resetsAt());
    }

    public boolean usedUp(int status, Long retryAfterSeconds) { // a 429 that means "come back tomorrow"
        return status == 429 && retryAfterSeconds != null && retryAfterSeconds > 60;
    }
```

Declaring the same name both ways stops the app at start-up.

### Every option

Only the name, `limit` and `period` are required.

| In `application.yaml` | In a class | What it sets | Default |
|---|---|---|---|
| (its name) | `resource()` | its name, used everywhere else | required |
| `label`, `unit` | `label()`, `unit()` | how it's shown: "Football Scores API", "calls" or "credits" | the name; "calls" |
| `limit`, `period` | `limit()`, `period()` | how many, and how often it starts again (`day`, `month`) | required |
| `reserve` | `reserve()` | kept spare: only essential work may spend it | 0 |
| `optional-floor` | `optionalFloor()` | optional work stops below this share of the limit | 0.3 (30%) |
| `headers` | `headers()` | where its answers say what's left: `x-ratelimit`, `ietf`, `ietf-structured` ([below](/steward/set-up/allowances/#usage-headers)) | none: Steward counts |
| `left-header`, `limit-header`, `used-header`, `cost-header` | `Headers.left(...)` | the API's own header names ([below](/steward/set-up/allowances/#its-own-header-names)) | none |
| `charges` | `charges()` | which answers cost, when its headers don't say: `always`, `not-for-errors`, `not-for-empty`, `only-with-data` ([Which answers cost](/steward/how-calls-are-counted/which-answers-cost/)) | `always` |
| `pace` | `pace()` | a speed limit too, e.g. `10/minute` ([Rate limits](/steward/rate-limits/)) | none |
| `recheck-after` | `recheckAfter()` | how old the API's number may get before the usage check is asked again | 15 minutes |
| `ask-above` | `askAbove()` | ask the person before work costing more than this share of what's left ([Ask first](/steward/usage/ask-first/)) | 0.1 (10%) |
| `mode` | `mode()` | `individual` (one person's or app's key) or `pooled` (one key for everyone: [Pooled allowances](/steward/usage/pooled-allowances/)) | `individual` |
| `per-user-limit`, `per-user-period` | `perUser()` | pooled: each person's ceiling and how often it starts again, e.g. 50 a day | none |
| – | `usage()` | how to ask the API's own count ([Where "left" comes from](/steward/how-calls-are-counted/where-left-comes-from/)) | none |
| – | `usageCost()` | what one usage check costs, counted each time | 0 |
| – | `usedUp(status, retryAfter)` | which answers mean the API refused a call as used up ([When the API refuses a call](/steward/how-calls-are-counted/when-the-api-refuses-a-call/)) | a 429 with `Retry-After` over a minute |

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

An API that says nothing in its answers can still have a usage endpoint ([`usage()`](/steward/set-up/allowances/#as-a-class)), or
Steward counts the calls itself.
{% endraw %}
