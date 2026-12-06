---
title: 'Which Answers Cost'
permalink: /steward/how-calls-are-counted/which-answers-cost/
nav_order: 2
parent: 'How Calls Are Counted'
grand_parent: 'Steward'
---

# Which Answers Cost

{% raw %}
If the API says what a call cost (in its headers), Steward uses that. If not, every answer counts as the declared
cost, unless you say which answers are free:

```java
public Charges charges() { return Charges.NOT_FOR_EMPTY; }
```

- **`ALWAYS`** (default) – every answer costs.
- **`NOT_FOR_ERRORS`** – errors (4xx, 5xx) are free.
- **`NOT_FOR_EMPTY`** – empty answers (204, or no body) are free.
- **`ONLY_WITH_DATA`** – errors and empty answers are free.

When only your app can tell, count from the answer:

```java
steward.spend("scores-api", 1, () -> client.results(team), r -> r.isEmpty() ? 0 : 1);
```

A `429 Too Many Requests` never counts: the call was refused, not used.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/how-calls-are-counted/where-left-comes-from/">&larr; Where "Left" Comes From</a>
<a href="/steward/how-calls-are-counted/when-the-count-can-drift/">When The Count Can Drift &rarr;</a>
</nav>
