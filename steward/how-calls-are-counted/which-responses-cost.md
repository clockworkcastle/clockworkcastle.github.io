---
title: 'Which Responses Cost'
permalink: /steward/how-calls-are-counted/which-responses-cost/
nav_order: 2
parent: 'How Calls Are Counted'
grand_parent: 'Steward'
---

# Which Responses Cost

{% raw %}
If the API says what a call cost (in its headers), Steward uses that. If not, every response counts as your estimated
cost, unless you say which responses are free:

```java
public Charges charges() { return Charges.NOT_FOR_EMPTY; }
```

- **`ALWAYS`** (default) – every response costs.
- **`NOT_FOR_ERRORS`** – errors (4xx, 5xx) are free.
- **`NOT_FOR_EMPTY`** – empty responses (204, or no body) are free.
- **`ONLY_WITH_DATA`** – errors and empty responses are free.

When only your app can tell, count from the response:

```java
steward.call("scores-api").costAtMost(1).run(() -> client.results(team), r -> r.isEmpty() ? 0 : 1);
```

A `429 Too Many Requests` never counts: the call was refused, not used.

### Options

| In `application.yaml` | In a class | What it sets | Required | Default |
|---|---|---|---|---|
| `charges` | `charges()` | which responses cost: `always`, `not-for-errors`, `not-for-empty`, `only-with-data` | no | `always` |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/how-calls-are-counted/where-remaining-comes-from/">&larr; Where "Remaining" Comes From</a>
<a href="/steward/how-calls-are-counted/when-the-count-can-drift/">When The Count Can Drift &rarr;</a>
</nav>
