---
title: 'Configuration'
permalink: /steward/configuration/
nav_order: 5
parent: 'Steward'
---

# Configuration

{% raw %}
### Each allowance

An allowance is a bean: a class of yours that implements the `Allowance` interface and overrides the methods it
needs (there's no builder). Only `resource`, `limit` and `period` are required; the rest have defaults. Here's the
Football Scores API with every method, so you can see them all; in practice you'd leave out the ones at their default
(marked):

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
    public long usageCost()        { return 0; }                         // default: GET /usage is free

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

The same allowance without a class, in `application.yaml` ([below](#in-applicationyaml)), except the usage check
and `usedUp`, which need code:

```yaml
steward:
  allowances:
    scores-api:
      label: Football Scores API
      limit: 1000
      period: day
      reserve: 50
      optional-floor: 0.3
      headers: x-ratelimit
      charges: not-for-errors
      pace: 10/minute
      recheck-after: 15m
```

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
| `usage()` | how to ask the API's own count, if it has a usage endpoint ([Storage](/steward/storage/)) | none |
| `recheckAfter()` | how old the API's number may get before the usage check is asked again | 15 minutes |
| `usageCost()` | what one usage check costs, counted each time | 0 |
| `usedUp(status, retryAfter)` | which answers mean the API refused a call as used up ([When the API refuses a call](#when-the-api-refuses-a-call)) | a 429 with `Retry-After` over a minute |

### In application.yaml

A simple allowance needs no class. Under `steward.allowances`, by its name:

```yaml
steward:
  allowances:
    scores-api:
      label: Football Scores API
      limit: 1000              # the fallback until the API says its own
      period: day              # or month
      reserve: 50
      headers: x-ratelimit     # or ietf, ietf-structured, none
      pace: 10/minute          # or 2/second; optional
```

Also: `unit`, `optional-floor`, `charges` (`not-for-errors` and so on), `recheck-after` (`5m`), and its own header
names instead of `headers`: `left-header`, `limit-header`, `used-header`, `cost-header`. A usage check needs code,
so an allowance with one is a bean. A name declared both ways stops the app at start-up.

### The app

In `application.yaml`:

| Property | What it does | Default |
|---|---|---|
| `steward.store` | `database` or `memory` ([Storage](/steward/storage/)) | the database, if there is one |
| `steward.create-tables` | `false`: your own migrations make its tables | `true` |
| `steward.catch-up-on-start` | ask each API's `usage()` at start-up; `false` in tests | `true` |
{% endraw %}
