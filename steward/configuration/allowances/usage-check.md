---
title: 'Usage Check'
permalink: /steward/configuration/allowances/usage-check/
nav_order: 2
parent: 'Allowances'
grand_parent: 'Configuration'
---

# Usage Check

{% raw %}
Some APIs have an endpoint that says how much is remaining, such as the example's `GET /usage`. Steward asks it to put
its own count right. Give the allowance its address, or a class that asks it:

<div class="tabs-begin"></div>

### In application.yaml

Its address; Steward sends a GET there (not counted as a call) and reads the response with the allowance's own
headers:

<div class="code-tabs-begin"></div>

```yaml
steward:
  allowances:
    scores-api:
      headers: x-ratelimit
      usage-url: https://api.football-scores.example/usage
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

#### Options

| In `application.yaml` | What it sets | Required | Default |
|---|---|---|---|
| `recheck-after` | how old the API's number may get before the usage check is asked again | no | 15 minutes |
| `steward.catch-up-on-start` | ask each API's usage check at start-up; `false` in tests | no | `true` |
| `usage-cost` | what one usage check costs, counted each time | no | 0 |
| `usage-url` | the API's usage endpoint, asked for its own count | no | none |

<div class="code-tabs-end"></div>

### In A Class

For a check that needs more, such as a key kept in your app's database, with a client that isn't connected to
Steward (the check isn't a call):

<div class="code-tabs-begin"></div>

```java
public Count usage() {
    Usage u = usageClient.get().uri("/usage").retrieve().body(Usage.class);   // GET /usage: what the API says is remaining
    return new Count(u.remaining(), u.limit(), u.resetsAt());
}
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

#### Methods

| Method | What it sets | Required | Default |
|---|---|---|---|
| `recheckAfter()` | how old the API's number may get before the usage check is asked again | no | 15 minutes |
| `usage()` | the API's usage endpoint, asked for its own count | no | none |
| `usageCost()` | what one usage check costs, counted each time | no | 0 |

<div class="code-tabs-end"></div>

<div class="tabs-end"></div>

Steward asks the usage check:

- **At start-up** – when it keeps its count in memory and doesn't know (`steward.catch-up-on-start: false` turns
  this off, for tests).
- **When the API refuses a call.**
- **Before a decision** (a call, an estimate, how many more fit, spare capacity, a plan) – once the API's own number
  is older than `recheckAfter()`: 15 minutes by default.

It never asks for a plain read (`now`, `all`, `available`), or while responses keep bringing the API's number. If the
API bills past its free amount rather than refusing, make `recheckAfter()` a minute or two, as long as its usage check
is free.

The limit you declare works the same way: it's the fallback until the API says its own, in its headers or its usage
check. Buy a bigger plan, and Steward follows the API.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/configuration/allowances/usage-headers/">&larr; Usage Headers</a>
<a href="/steward/configuration/allowances/rate-limits/">Rate Limits &rarr;</a>
</nav>
