---
title: 'Annotations'
permalink: /steward/fetching/annotations/
nav_order: 6
parent: 'Fetching'
grand_parent: 'Steward'
---

# Annotations

{% raw %}
| Annotation | What it sets | Required | Default |
|---|---|---|---|
| `@Cost("…")` | what one call costs: a number, or an expression over its arguments | no | learnt; 1 until then |
| `@ForEach(param, values, atMost, after)` | one call per value; `atMost` while not known yet; the call that makes them known | no | one call |
| `@Importance(priority)` | the [priority](/steward/usage/priorities/) its calls run at | no | the caller's (`Steward.at`), else `NORMAL` |
| `@Pages(param, atMost, until)` | a page loop whose length the responses say | no | one page |
| `@SaveWith(value, has)` | where the response goes; whether it's still there | no | not saved |
| `@StaleAfter("6h")` | how long after it's fetched its data goes stale: a duration or `forever` | no | always due |
| `@StepByStep` | a plan may make some of its calls, in order | no | all or none |
| `@With(param, value)` | a parameter the same for every call | no | none |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/fetching/plans-from-endpoints/">&larr; Plans From Endpoints</a>
<a href="/steward/fetching/options/">Options &rarr;</a>
</nav>
