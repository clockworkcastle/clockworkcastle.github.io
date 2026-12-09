---
title: 'Annotations'
permalink: /steward/reference/annotations/
nav_order: 2
parent: 'Reference'
grand_parent: 'Steward'
---

# Annotations

{% raw %}
| Annotation | What it sets | Required | Default |
|---|---|---|---|
| `@Cost("…")`{:.language-java .highlight} | what one call costs: a number, an expression over its arguments, or your own bean's method | no | learnt; 1 until then |
| `@CountFrom("#response…")`{:.language-java .highlight} | where a response says the API's remaining count, when no headers do (an SDK that shows it) | no | – |
| `@ForEach(param, values, atMost, after)`{:.language-java .highlight} | one call per value; `atMost` while not known yet; the call that makes them known | no | one call |
| `@Importance(priority)`{:.language-java .highlight} | the [priority](/steward/spending/priorities/) its calls run at | no | `Priority.NORMAL` |
| `@Pages(param, atMost, until)`{:.language-java .highlight} | a page loop whose length the responses say | no | one page |
| `@SaveWith(value, has)`{:.language-java .highlight} | where the response goes; whether it's still there | no | not saved |
| `@StaleAfter("6h")`{:.language-java .highlight} | how long after it's fetched its data goes stale: a duration or `forever` | no | always due |
| `@StepByStep`{:.language-java .highlight} | a plan may make some of its calls, in order | no | all or none |
| `@StewardEndpoints("scores-api")`{:.language-java .highlight} | on an interface your own class implements: the allowance its calls spend | yes, for one | – |
| `@With(param, value)`{:.language-java .highlight} | a parameter the same for every call | no | none |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/reference/how-calls-are-counted/">&larr; How Calls Are Counted</a>
<a href="/steward/reference/fetching-options/">Fetching Options &rarr;</a>
</nav>
