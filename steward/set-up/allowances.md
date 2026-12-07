---
title: 'Allowances'
permalink: /steward/set-up/allowances/
nav_order: 1
parent: 'Set Up'
grand_parent: 'Steward'
has_children: true
has_toc: false
---

# Allowances

{% raw %}
An allowance is how much you may use of one API (or anything with a limit: database reads, AI tokens), such as 1,000
calls a day, and Steward checks every call against it. Declare one for each: in `application.yaml`, as a Spring bean
or as a plain Java class. All three have the same [options](/steward/set-up/allowances/#options). Only a usage check that needs something
from outside your configuration, such as a key kept in your app's database, needs a class.

<div class="tabs-begin"></div>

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
      headers: x-ratelimit       # where its responses say what's left
```

### As A Spring Bean

A class that implements `Allowance`, overriding what it needs, made a bean with `@Component`:

```java
@Component
class ScoresAllowance implements Allowance {
    public String resource() { return "scores-api"; }          // its name, used everywhere else
    public String label()    { return "Football Scores API"; }
    public long limit()      { return 1000; }                  // a day: the fallback until the API says its own
    public Period period()   { return Period.DAY; }            // starts again at midnight UTC
    public long reserve()    { return 50; }                    // only essential work may spend these
    public Headers headers() { return Headers.X_RATELIMIT; }   // where its responses say what's left
}
```

### As A Plain Java Class

In plain Java, Dropwizard, Quarkus or any other app without Spring: the same class without `@Component`. Create
Steward with it once, and keep it for the app's life:

```java
class ScoresAllowance implements Allowance {
    public String resource() { return "scores-api"; }          // its name, used everywhere else
    public String label()    { return "Football Scores API"; }
    public long limit()      { return 1000; }                  // a day: the fallback until the API says its own
    public Period period()   { return Period.DAY; }            // starts again at midnight UTC
    public long reserve()    { return 50; }                    // only essential work may spend these
    public Headers headers() { return Headers.X_RATELIMIT; }   // where its responses say what's left
}

JdbcAllowanceStore store = new JdbcAllowanceStore(dataSource);   // where the count is kept (Storage), or
store.createTable();                                              //   new MemoryAllowanceStore()
Steward steward = new Steward(List.of(new ScoresAllowance()), store);
```

The other steps work the same, with [Java's own `HttpClient`](#javas-httpclient). Without Spring there's
no `application.yaml`, `@Spends`, 503 or Actuator endpoint ([Limitations](/steward/reference/limitations/)).

<div class="tabs-end"></div>

`headers` is where the API's responses say what's left, so Steward's count matches the API's. Check which your API
sends in [Usage Headers](/steward/set-up/allowances/usage-headers/).

### Options

| In `application.yaml` | In a class (bean or plain) | What it sets | Required | Default |
|---|---|---|---|---|
| `steward.allowances.<name>` | `resource()` | its name, used everywhere else | yes | – |
| `label`, `unit` | `label()`, `unit()` | how it's shown: "Football Scores API"; "calls", "credits", "tokens", "reads" | no | the name; "calls" |
| `limit`, `period` | `limit()`, `period()` | how many, and how often it starts again (`day`, `month`) | yes | – |
| `reserve` | `reserve()` | kept spare: only essential work may spend it | no | 0 |
| `optional-floor` | `optionalFloor()` | optional work stops below this share of the limit | no | 0.3 (30%) |
| `headers` | `headers()` | where its responses say what's left: `x-ratelimit`, `ietf`, `ietf-structured` ([Usage Headers](/steward/set-up/allowances/usage-headers/)) | no | none: Steward counts |
| `left-header`, `limit-header`, `used-header`, `cost-header` | `Headers.left(...)` | the API's own header names ([Usage Headers](/steward/set-up/allowances/usage-headers/#its-own-header-names)) | no | none |
| `charges` | `charges()` | which responses cost, when its headers don't say: `always`, `not-for-errors`, `not-for-empty`, `only-with-data` ([Which Responses Cost](/steward/how-calls-are-counted/which-responses-cost/)) | no | `always` |
| `pace` | `pace()` | a speed limit too, e.g. `10/minute` ([Rate Limits](/steward/rate-limits/)) | no | none |
| `pace-wait` | `pace().waitingAtMost(...)` | the longest a call waits for a free slot | no | a minute |
| `recheck-after` | `recheckAfter()` | how old the API's number may get before the usage check is asked again | no | 15 minutes |
| `ask-above` | `askAbove()` | ask the person before work costing more than this share of what's left ([Ask First](/steward/usage/ask-first/)) | no | 0.1 (10%) |
| `mode` | `mode()` | `individual` (one person's or app's key) or `pooled` (one key for everyone: [Pooled Allowances](/steward/usage/pooled-allowances/)) | no | `individual` |
| `per-user-limit`, `per-user-period` | `perUser()` | pooled: each person's ceiling and how often it starts again, e.g. 50 a day | no | none |
| `usage-url` | `usage()` | the API's usage endpoint, asked for its own count ([Where "Left" Comes From](/steward/how-calls-are-counted/where-left-comes-from/)); a class when it needs a key from outside configuration | no | none |
| `usage-cost` | `usageCost()` | what one usage check costs, counted each time | no | 0 |
| `used-up-status`, `used-up-retry-after` | `usedUp(status, retryAfter)` | which responses mean the API refused a call as used up ([When The API Refuses A Call](/steward/how-calls-are-counted/when-the-api-refuses-a-call/)) | no | 429, over 60s |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/set-up/">&larr; Set Up</a>
<a href="/steward/set-up/allowances/usage-headers/">Usage Headers &rarr;</a>
</nav>
