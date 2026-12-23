---
title: 'When The API Refuses A Call'
permalink: /steward/configuration/allowances/when-the-api-refuses-a-call/
nav_order: 5
parent: 'Allowances'
grand_parent: 'Configuration'
---

# When The API Refuses A Call

{% raw %}
Sometimes Steward thinks there's room and the API says no: another app used the rest, or the count drifted. Steward
doesn't count the refused call, and puts its count right straight away:

1. **From the refusal's usage headers** – if it has them.
2. **Else from the usage check** – if there is one.
3. **Else by sending nothing** – until the refusal's `Retry-After`, or the reset.

Which responses mean "used up" is the allowance's to say. By default it's a `429` whose `Retry-After` is more than a
minute away (a shorter one is a [rate limit](/steward/configuration/allowances/rate-limits/)'s). An API that says it differently names it:

<div class="tabs-begin"></div>

## In application.yaml

<div class="code-tabs-begin"></div>

```yaml
steward:
  allowances:
    scores-api:
      used-up-status: 401        # an API that responds with 401
      used-up-retry-after: 0s    # whatever its Retry-After
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

### Options

| In `application.yaml` | What it sets | Required | Default |
|---|---|---|---|
| `used-up-status`, `used-up-retry-after` | which responses mean the API refused a call as used up (such as `401`, `0s`: any `Retry-After`) | no | 429, over 60s |

<div class="code-tabs-end"></div>

## In A Class

<div class="code-tabs-begin"></div>

```java
public boolean usedUp(int status, Long retryAfterSeconds) { return status == 401; }   // an API that responds with 401
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

### Methods

| Method | What it sets | Required | Default |
|---|---|---|---|
| `usedUp(status, retryAfter)` | which responses mean the API refused a call as used up (such as `401`, `0s`: any `Retry-After`) | no | 429, over 60s |

<div class="code-tabs-end"></div>

<div class="tabs-end"></div>
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/configuration/allowances/which-responses-cost/">&larr; Which Responses Cost</a>
<a href="/steward/configuration/storage/">Storage &rarr;</a>
</nav>
