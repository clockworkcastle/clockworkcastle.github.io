---
title: 'Learnt Costs'
permalink: /steward/usage/learnt-costs/
nav_order: 5
parent: 'Usage'
grand_parent: 'Steward'
---

# Learnt Costs

{% raw %}
The actual cost of work, learnt from its runs, in place of your estimated cost, for work that can't be costed in advance: how many calls it makes depends on what happens while it runs. In the
example, a live match is 2 calls a refresh (`/live` and `/stats`), plus one for each event (`/events/{n}`), and nobody
knows how many there will be.

```java
steward.likely(LIVE_MATCH, refreshes, settings);   // 132: the average of recent runs
steward.most(LIVE_MATCH, refreshes, settings);     // 141: the highest, for a cautious "does a busy one fit?"
```

Steward learns from the runs it has seen under the same settings label; you only read the result:

| | Actual cost | Estimate for the next run |
|---|---|---|
| Before any run | | **120**: your estimated cost, 2 × 60 refreshes |
| Run 1 (9 events) | 129 | 120: fewer than 3 runs, still your estimate |
| Run 2 (21) | 141 | 120 |
| Run 3 (6) | 126 | **about 132**: the average of 129, 141 and 126 |
| Run 11 on | | the average of the last 10 runs |

- **New settings** – change them (refresh every 60 s, a new label) and it starts again from your estimated cost.
- **An estimate, never a promise** – a busy run costs more than the average, a quiet one less. The calls *remaining* are
  exact; what work *will* cost is not. That's why the lines say "about", and why the reserve exists.
- **Only estimates change** – never a limit, the reserve or your settings.
- **Known costs need no learning** – 5 items = 5 calls: give it its exact units.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/estimates/">&larr; Estimates</a>
<a href="/steward/usage/pooled-allowances/">Pooled Allowances &rarr;</a>
</nav>
