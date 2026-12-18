---
title: 'Which Responses Cost'
permalink: /steward/configuration/allowances/which-responses-cost/
nav_order: 4
parent: 'Allowances'
grand_parent: 'Configuration'
---

# Which Responses Cost

{% raw %}
If the API says what a call cost (in its headers), Steward uses that. If not, every response counts as your estimated
cost, unless you say which responses are free:

<div class="tabs-begin"></div>

### In application.yaml

<div class="code-tabs-begin"></div>

```yaml
steward:
  allowances:
    scores-api:
      charges: not-for-empty     # empty responses (204, or no body) are free
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

#### Options

| In `application.yaml` | What it sets | Required | Default |
|---|---|---|---|
| `charges` | which responses cost: `always`, `not-for-errors`, `not-for-empty`, `only-with-data` | no | `always` |

<div class="code-tabs-end"></div>

### In A Class

<div class="code-tabs-begin"></div>

```java
public Charges charges() { return Charges.NOT_FOR_EMPTY; }
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

#### Methods

| Method | What it sets | Required | Default |
|---|---|---|---|
| `charges()` | which responses cost: `always`, `not-for-errors`, `not-for-empty`, `only-with-data` | no | `always` |

<div class="code-tabs-end"></div>

<div class="tabs-end"></div>

- **`ALWAYS`** (default) – every response costs.
- **`NOT_FOR_ERRORS`** – errors (4xx, 5xx) are free.
- **`NOT_FOR_EMPTY`** – empty responses (204, or no body) are free.
- **`ONLY_WITH_DATA`** – errors and empty responses are free.

When only your app can tell, count from the response:

```java
steward.spend("scores-api").costAtMost(1).run(() -> client.results(team), r -> r.isEmpty() ? 0 : 1);
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

A `429 Too Many Requests` never counts: the call was refused, not used.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/configuration/allowances/rate-limits/">&larr; Rate Limits</a>
<a href="/steward/configuration/allowances/when-the-api-refuses-a-call/">When The API Refuses A Call &rarr;</a>
</nav>
