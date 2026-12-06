---
title: 'Configuration'
permalink: /steward/reference/configuration/
nav_order: 1
parent: 'Reference'
grand_parent: 'Steward'
---

# Configuration

{% raw %}
Every option in one place: each allowance's, as a class or in `application.yaml`, then the app's.

### Each allowance

An allowance is a class of yours (a bean, in a Spring app) that implements `Allowance` and overrides what it needs.
Only `resource`, `limit` and `period` are required; the rest have defaults. Here's the Football Scores API with every
method, so you can see them all; in practice you'd leave out the ones marked default:

```java
@Component
class ScoresAllowance implements Allowance {

    private final RestClient usageClient;   // a plain client, without the interceptor: the usage check isn't a call

    ScoresAllowance(RestClient.Builder builder) {
        this.usageClient = builder.baseUrl("https://api.football-scores.example").build();
    }

    public String resource()       { return "scores-api"; }              // required: its name everywhere else
    public String label()          { return "Football Scores API"; }     // default: the name
    public String unit()           { return "calls"; }                   // default
    public long limit()            { return 1000; }                      // required: the fallback until the API says its own
    public Period period()         { return Period.DAY; }                // required: DAY or MONTH
    public long reserve()          { return 50; }                        // default 0: kept for essential work
    public double optionalFloor()  { return 0.3; }                       // default: optional work stops below 30%
    public Headers headers()       { return Headers.X_RATELIMIT; }       // default NONE: Steward counts
    public Charges charges()       { return Charges.NOT_FOR_ERRORS; }    // default ALWAYS: errors are free here
    public Pace pace()             { return Pace.perMinute(10); }        // default NONE: a speed limit too
    public Duration recheckAfter() { return Duration.ofMinutes(15); }    // default
    public double askAbove()       { return 0.1; }                       // default: ask before 10% of what's left
    public long usageCost()        { return 0; }                         // default: GET /usage is free
    public Mode mode()             { return Mode.INDIVIDUAL; }           // default: this app's own key (POOLED: shared)
    public PerUser perUser()       { return null; }                      // default: none (pooled: e.g. new PerUser(50, Period.DAY))

    public boolean usedUp(int status, Long retryAfterSeconds) {         // default: a 429 with a long Retry-After
        return status == 429 && retryAfterSeconds != null && retryAfterSeconds > 60;
    }

    public Count usage() {                                               // default: none
        Usage u = usageClient.get().uri("/usage").retrieve().body(Usage.class);
        return new Count(u.left(), u.limit(), u.resetsAt());
    }

    record Usage(long left, long limit, Instant resetsAt) { }            // GET /usage's answer
}
```

The same allowance can go in `application.yaml` instead, with no class ([below](/steward/set-up/declare-an-allowance/#in-applicationyaml)).

What each one does:

| Override | What it sets | Default |
|---|---|---|
| `resource()` | its name, used everywhere else | required |
| `label()`, `unit()` | how it's shown: "Football Scores API", "calls" or "credits" | the name; "calls" |
| `limit()`, `period()` | how many, and how often it starts again (`DAY`, `MONTH`) | required |
| `reserve()` | kept spare: only essential work may spend it | 0 |
| `optionalFloor()` | optional work stops below this share of the limit | 0.3 (30%) |
| `headers()` | where its answers say what's left | none: Steward counts |
| `charges()` | which answers cost, when its headers don't say ([How calls are counted](/steward/how-calls-are-counted/)) | every answer |
| `pace()` | a rate limit too ([Rate limits](/steward/rate-limits/)) | none |
| `usage()` | how to ask the API's own count, if it has a usage endpoint ([Where "left" comes from](/steward/how-calls-are-counted/where-left-comes-from/)) | none |
| `recheckAfter()` | how old the API's number may get before the usage check is asked again | 15 minutes |
| `askAbove()` | ask the person before work costing more than this share of what's left ([Ask first](/steward/usage/ask-first/)) | 0.1 (10%) |
| `usageCost()` | what one usage check costs, counted each time | 0 |
| `mode()` | `INDIVIDUAL` (one person's or app's key) or `POOLED` (one key for everyone: [Pooled allowances](/steward/usage/pooled-allowances/)) | `INDIVIDUAL` |
| `perUser()` | pooled: each person's ceiling and its period, e.g. 50 a day | none |
| `usedUp(status, retryAfter)` | which answers mean the API refused a call as used up ([When the API refuses a call](/steward/how-calls-are-counted/when-the-api-refuses-a-call/)) | a 429 with `Retry-After` over a minute |

### In application.yaml

A simple allowance needs no class. Under `steward.allowances`, by its name; here's the one above, every option shown:

```yaml
steward:
  allowances:
    scores-api:
      label: Football Scores API
      unit: calls
      limit: 1000              # required: the fallback until the API says its own
      period: day              # required: day or month
      reserve: 50
      optional-floor: 0.3
      headers: x-ratelimit     # or ietf, ietf-structured, none
      charges: not-for-errors  # or always, not-for-empty, only-with-data
      pace: 10/minute          # or 2/second
      recheck-after: 15m
      ask-above: 0.1           # 0: ask the person every time
      mode: individual         # or pooled
      per-user-limit: 50       # pooled only: each person's ceiling...
      per-user-period: day     # ...and how often it starts again (default: the allowance's period)
```

Instead of `headers`, an API's own header names: `left-header`, `limit-header`, `used-header`, `cost-header`. The
usage check and `usedUp` need code, so an allowance with them is a bean. A name declared both ways stops the app at
start-up.

### The app

In `application.yaml`, how the `Steward` bean is made (Spring Boot only):

| Property | What it does | Default |
|---|---|---|
| `steward.store` | `database` or `memory` ([Storage](/steward/storage/)) | the database, if there is one |
| `steward.create-tables` | `false`: your own migrations make its tables | `true` |
| `steward.catch-up-on-start` | ask each API's `usage()` at start-up; `false` in tests | `true` |
| `steward.pooled.user-from-principal` | run each web request as its signed-in user (pooled allowances) | `false` |
{% endraw %}
