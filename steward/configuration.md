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

### The app

In `application.yaml`:

| Property | What it does | Default |
|---|---|---|
| `steward.store` | `database` or `memory` ([Storage](/steward/storage/)) | the database, if there is one |
| `steward.create-tables` | `false`: your own migrations make its tables | `true` |
| `steward.catch-up-on-start` | ask each API's `usage()` at start-up; `false` in tests | `true` |
{% endraw %}
