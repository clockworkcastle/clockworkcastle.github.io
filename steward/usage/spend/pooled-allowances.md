---
title: 'Pooled Allowances'
permalink: /steward/usage/spend/pooled-allowances/
nav_order: 3
parent: 'Spend'
grand_parent: 'Usage'
---

# Pooled Allowances

{% raw %}
One paid key serves everyone (a hosted app). Mark its allowance pooled, and give each person a ceiling if you want
one:

<div class="tabs-begin"></div>

### In application.yaml

<div class="code-tabs-begin"></div>

```yaml
steward:
  allowances:
    scores-api:
      mode: pooled               # one key for everyone
      per-user-limit: 50         # each person's ceiling ...
      per-user-period: day       # ... a day
  pooled:
    user-from-principal: true    # a web request is its signed-in user's
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

#### Options

| In `application.yaml` | What it sets | Required | Default |
|---|---|---|---|
| `mode` | `individual` or `pooled` | no | `individual` |
| `per-user-limit`, `per-user-period` | each person's ceiling and how often it starts again | no | none; the allowance's period |
| `steward.pooled.user-from-principal` | run each web request as its signed-in user | no | `false` |

<div class="code-tabs-end"></div>

### In A Class

<div class="code-tabs-begin"></div>

```java
public Mode mode() { return Mode.POOLED; }                         // one key for everyone
public PerUser perUser() { return new PerUser(50, Period.DAY); }   // each person's ceiling: 50 a day
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

#### Methods

| Method | What it sets | Required | Default |
|---|---|---|---|
| `mode()` | `individual` or `pooled` | no | `individual` |
| `perUser()` | each person's ceiling and how often it starts again | no | none; the allowance's period |

<div class="code-tabs-end"></div>

<div class="tabs-end"></div>

Then run each person's work as theirs. Work outside `as` (scheduled fetches, data everyone reads) is the pool's:

```java
Steward.as("user-42", () -> scores.refresh(league));   // counts towards the pool and user-42

Steward.Share s = steward.share("scores-api", "user-42");
s.remaining();        // 10 (of their 50 today)
s.available();   // 6: the pool can only give 6 now, so that's what they can do
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

- **A ceiling, not a ration** – a person can never use more than the pool can give: what's available inside `as` (and
  so every check, confirmation, What Fits and breakdown) is the smaller of what's remaining of their limit and what the pool can
  give.
- **Refusals say which** – "Your share: 50 of 50 calls used today, resets 00:00 UTC", or the pool's usual line.
- **Signed-in users** – in a Spring web app, `steward.pooled.user-from-principal: true` runs each request as its
  signed-in user (the principal's name). Pass an id, never personal data: it's kept in `steward_share`.
- **Only need "N a day each"?** That's a table and a check; you may not need Steward for it. Pooled allowances earn
  their place for keeping the pool in step with the API, priorities across people, and every answer being per person.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/spend/balance/">&larr; Balance</a>
<a href="/steward/usage/spend/when-a-call-is-refused/">When A Call Is Refused &rarr;</a>
</nav>
