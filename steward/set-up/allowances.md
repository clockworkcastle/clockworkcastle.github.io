---
title: 'Allowances'
permalink: /steward/set-up/allowances/
nav_order: 2
parent: 'Set Up'
grand_parent: 'Steward'
has_children: true
has_toc: false
---

# Allowances

{% raw %}
An allowance is how much you may use of one API, such as 1,000
calls a day, and Steward checks every call against it. Declare one for each: in `application.yaml`, as a Spring bean
or as a plain Java class. All three have the same [options](/steward/endpoints/options/). Only a usage check that needs something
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
      headers: x-ratelimit       # where its responses say what's remaining
      fetch:                     # when an endpoint's calls are due again (no rule: always due)
        - path: /fixtures/**
          fresh-for: 6h
        - path: /results/**
          fresh-for: forever     # last season never changes
        - path: /teams/*/squad
          fresh-for: 1d
        - path: /odds/**
          fresh-for: 10m
      stale-if-low: 24h          # only the reserve left: a due read uses what's saved, up to a day old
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
    public Headers headers() { return Headers.X_RATELIMIT; }   // where its responses say what's remaining
    public Map<String, Duration> freshFor() {                  // when an endpoint's calls are due again
        return Map.of("/fixtures/**", Duration.ofHours(6), "/results/**", FreshnessPolicy.FOREVER,
                "/teams/*/squad", Duration.ofDays(1), "/odds/**", Duration.ofMinutes(10));
    }
    public Duration staleIfLow() { return Duration.ofHours(24); }   // only the reserve left: what's saved, up to a day old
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
    public Headers headers() { return Headers.X_RATELIMIT; }   // where its responses say what's remaining
    public Map<String, Duration> freshFor() {                  // when an endpoint's calls are due again
        return Map.of("/fixtures/**", Duration.ofHours(6), "/results/**", FreshnessPolicy.FOREVER,
                "/teams/*/squad", Duration.ofDays(1), "/odds/**", Duration.ofMinutes(10));
    }
    public Duration staleIfLow() { return Duration.ofHours(24); }   // only the reserve left: what's saved, up to a day old
}

JdbcAllowanceStore store = new JdbcAllowanceStore(dataSource);   // where the count is kept (Storage), or
store.createTable();                                              //   new MemoryAllowanceStore()
Steward steward = new Steward(List.of(new ScoresAllowance()), store);
```

This `steward` is the one the [external APIs](/steward/set-up/external-apis/) are given (Without Spring Boot). Without Spring there's
no `application.yaml`, `@Spends`, 503 or Actuator endpoint: one of Steward's [limitations](/steward/reference/limitations/).

<div class="tabs-end"></div>

`headers` is where the API's responses say what's remaining, so Steward's count matches the API's. Check which your API
sends in [Usage Headers](/steward/set-up/allowances/usage-headers/). `fetch` says how long each [endpoint](/steward/endpoints/)'s calls stay fresh, by path
(first match wins; a duration or `forever`); a path with no rule is always due. (`freshFor()` in a class keeps the
order you give with a `LinkedHashMap`.)

### Options

| In `application.yaml` | In a class (bean or plain) | What it sets | Required | Default |
|---|---|---|---|---|
| `ask-above` | `askAbove()` | [check with the person](/steward/usage/confirmation/) before work costing more than this share of what's remaining | no | 0.1 (10%) |
| `charges` | `charges()` | [which responses cost](/steward/how-calls-are-counted/which-responses-cost/), when its headers don't say: `always`, `not-for-errors`, `not-for-empty`, `only-with-data` | no | `always` |
| `fetch` (`path`, `fresh-for`) | `freshFor()` | when an [endpoint](/steward/endpoints/)'s calls are due again, by path, first match wins: a duration or `forever` | no | none: always due |
| `headers` | `headers()` | the [usage headers](/steward/set-up/allowances/usage-headers/) its responses say what's remaining in: `x-ratelimit`, `ietf`, `ietf-structured` | no | none: Steward counts |
| `label`, `unit` | `label()`, `unit()` | how it's shown: "Football Scores API"; "calls", "credits" | no | the name; "calls" |
| `remaining-header`, `limit-header`, `used-header`, `cost-header` | `Headers.remaining(...)` | the API's [own header names](/steward/set-up/allowances/usage-headers/#its-own-header-names) | no | none |
| `limit`, `period` | `limit()`, `period()` | how many, and how often it starts again (`day`, `month`) | yes | – |
| `mode` | `mode()` | [`individual`](/steward/#modes) (one person's or app's key) or [`pooled`](/steward/usage/pooled-allowances/) (one key for everyone) | no | `individual` |
| `optional-floor` | `optionalFloor()` | optional work stops below this share of the limit | no | 0.3 (30%) |
| `pace` | `pace()` | a [speed limit](/steward/rate-limits/) too, e.g. `10/minute` | no | none |
| `pace-wait` | `pace().waitingAtMost(...)` | the longest a call waits for a free slot | no | a minute |
| `per-user-limit`, `per-user-period` | `perUser()` | pooled: each person's ceiling and how often it starts again, e.g. 50 a day | no | none |
| `recheck-after` | `recheckAfter()` | how old the API's number may get before the usage check is asked again | no | 15 minutes |
| `reserve` | `reserve()` | kept spare: only essential work may spend it | no | 0 |
| `stale-if-low` | `staleIfLow()` | when only the reserve is left, how old saved data a due [read](/steward/endpoints/reading/) may use rather than refusing | no | never |
| `steward.allowances.<name>` | `resource()` | its name, used everywhere else | yes | – |
| `usage-cost` | `usageCost()` | what one usage check costs, counted each time | no | 0 |
| `usage-url` | `usage()` | the API's usage endpoint, asked for [its own count](/steward/how-calls-are-counted/where-remaining-comes-from/); a class when it needs a key from outside configuration | no | none |
| `used-up-status`, `used-up-retry-after` | `usedUp(status, retryAfter)` | which responses mean the API [refused a call](/steward/how-calls-are-counted/when-the-api-refuses-a-call/) as used up | no | 429, over 60s |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/set-up/external-apis/other-clients/">&larr; Other Clients</a>
<a href="/steward/set-up/allowances/usage-headers/">Usage Headers &rarr;</a>
</nav>
