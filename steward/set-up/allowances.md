---
title: 'Allowances'
permalink: /steward/set-up/allowances/
nav_order: 1
parent: 'Set up'
grand_parent: 'Steward'
---

# Allowances

{% raw %}
An allowance is how much you may use of one API (or anything with a limit: database reads, AI tokens), such as 1,000
calls a day, and Steward checks every call against it. Declare one for each: in `application.yaml`, as a Spring bean
or as a plain Java class. All three have the same [options](/steward/set-up/allowances/#options), except two that only a class can have.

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

### As a Spring bean

The same allowance as a class that implements `Allowance`, overriding what it needs, made a bean with `@Component`:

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

A class can also have the two options that need code: asking the API what's left (`usage()`), and which refusals
mean it's used up (`usedUp`):

```java
    public Count usage() {                                     // GET /usage: what the API says is left
        Usage u = usageClient.get().uri("/usage").retrieve().body(Usage.class);   // a client without the interceptor
        return new Count(u.left(), u.limit(), u.resetsAt());
    }

    public boolean usedUp(int status, Long retryAfterSeconds) { // a 429 that means "come back tomorrow"
        return status == 429 && retryAfterSeconds != null && retryAfterSeconds > 60;
    }
```

### As a plain Java class

In plain Java, Dropwizard, Quarkus or any other app without Spring, nothing is made for you. It's the same class
without `@Component`; create Steward with it once, and keep it for the app's life:

```java
class ScoresAllowance implements Allowance {
    public String resource() { return "scores-api"; }
    public long limit()      { return 1000; }
    public Period period()   { return Period.DAY; }
    // ...the rest as above
}

JdbcAllowanceStore store = new JdbcAllowanceStore(dataSource);   // where the count is kept (Storage), or
store.createTable();                                              //   new MemoryAllowanceStore()
Steward steward = new Steward(List.of(new ScoresAllowance()), store);
```

The other steps work the same, with Java's own `HttpClient` ([Other clients](/steward/set-up/other-clients/)). Without Spring there's
no `application.yaml`, `@Spends`, 503 or Actuator endpoint ([Limitations](/steward/reference/limitations/)).

### Options

Only the name, `limit` and `period` are required.

| In `application.yaml` | In a class (bean or plain) | What it sets | Default |
|---|---|---|---|
| (its name) | `resource()` | its name, used everywhere else | required |
| `label`, `unit` | `label()`, `unit()` | how it's shown: "Football Scores API"; "calls", "credits", "tokens", "reads" | the name; "calls" |
| `limit`, `period` | `limit()`, `period()` | how many, and how often it starts again (`day`, `month`) | required |
| `reserve` | `reserve()` | kept spare: only essential work may spend it | 0 |
| `optional-floor` | `optionalFloor()` | optional work stops below this share of the limit | 0.3 (30%) |
| `headers` | `headers()` | where its answers say what's left: `x-ratelimit`, `ietf`, `ietf-structured` ([Usage headers](/steward/set-up/usage-headers/)) | none: Steward counts |
| `left-header`, `limit-header`, `used-header`, `cost-header` | `Headers.left(...)` | the API's own header names ([Usage headers](/steward/set-up/usage-headers/#its-own-header-names)) | none |
| `charges` | `charges()` | which answers cost, when its headers don't say: `always`, `not-for-errors`, `not-for-empty`, `only-with-data` ([Which answers cost](/steward/how-calls-are-counted/which-answers-cost/)) | `always` |
| `pace` | `pace()` | a speed limit too, e.g. `10/minute` ([Rate limits](/steward/rate-limits/)) | none |
| `recheck-after` | `recheckAfter()` | how old the API's number may get before the usage check is asked again | 15 minutes |
| `ask-above` | `askAbove()` | ask the person before work costing more than this share of what's left ([Ask first](/steward/usage/ask-first/)) | 0.1 (10%) |
| `mode` | `mode()` | `individual` (one person's or app's key) or `pooled` (one key for everyone: [Pooled allowances](/steward/usage/pooled-allowances/)) | `individual` |
| `per-user-limit`, `per-user-period` | `perUser()` | pooled: each person's ceiling and how often it starts again, e.g. 50 a day | none |
| – | `usage()` | how to ask the API's own count ([Where "left" comes from](/steward/how-calls-are-counted/where-left-comes-from/)) | none |
| – | `usageCost()` | what one usage check costs, counted each time | 0 |
| – | `usedUp(status, retryAfter)` | which answers mean the API refused a call as used up ([When the API refuses a call](/steward/how-calls-are-counted/when-the-api-refuses-a-call/)) | a 429 with `Retry-After` over a minute |

Declaring the same name both ways stops the app at start-up.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/set-up/">&larr; Set up</a>
<a href="/steward/set-up/usage-headers/">Usage headers &rarr;</a>
</nav>
