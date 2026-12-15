---
title: 'Rate Limits'
permalink: /steward/configuration/allowances/rate-limits/
nav_order: 3
parent: 'Allowances'
grand_parent: 'Configuration'
---

# Rate Limits

{% raw %}
Some APIs limit speed as well as the total: 1,000 a day **and** 10 a minute. Declare it on the allowance:

<div class="tabs-begin"></div>

### In application.yaml

<div class="code-tabs-begin"></div>

```yaml
steward:
  allowances:
    scores-api:
      pace: 10/minute            # default: none
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

#### Options

| In `application.yaml` | What it sets | Required | Default |
|---|---|---|---|
| `pace` | a speed limit as well as the total (such as `10/minute`, `2/second`; `Pace.perMinute(10)`) | no | none |
| `pace-wait` | the longest a call waits for a free slot (such as `5s`) | no | a minute |

<div class="code-tabs-end"></div>

### In A Class

<div class="code-tabs-begin"></div>

```java
public Pace pace() { return Pace.perMinute(10); }   // default: none
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

#### Methods

| Method | What it sets | Required | Default |
|---|---|---|---|
| `.waitingAtMost(Duration)` | the longest a call waits for a free slot (such as `5s`) | no | a minute |
| `pace()` | a speed limit as well as the total (such as `10/minute`, `2/second`; `Pace.perMinute(10)`) | no | none |

<div class="code-tabs-end"></div>

<div class="tabs-end"></div>

A call past the pace waits for the next free slot, up to a minute. One that would wait longer is refused:

```
Too fast: 10 calls a minute, the next can go in 40 s
```

- **Shorter waits** – `Pace.perMinute(10).waitingAtMost(Duration.ofSeconds(5))`.
- **Per second** – `Pace.perSecond(2)`.

It's a simple window, for one app. For bursts, several windows or retries, use a rate limiter such as Bucket4j
beside Steward.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/configuration/allowances/usage-check/">&larr; Usage Check</a>
<a href="/steward/configuration/allowances/which-responses-cost/">Which Responses Cost &rarr;</a>
</nav>
