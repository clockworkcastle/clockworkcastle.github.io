---
title: 'Configuration'
permalink: /steward/configuration/
nav_order: 5
parent: 'Steward'
---

# Configuration

{% raw %}
### Each allowance

An allowance is configured by the methods its bean overrides (as in [Set up](/steward/set-up/)). Only `resource`, `limit` and
`period` are required; the others have defaults. For example, to let optional work run until 10% is left:

```java
public double optionalFloor() { return 0.1; }
```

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
