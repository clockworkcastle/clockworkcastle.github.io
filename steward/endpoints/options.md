---
title: 'Options'
permalink: /steward/endpoints/options/
nav_order: 7
parent: 'Endpoints'
grand_parent: 'Steward'
---

# Options

{% raw %}
| In `application.yaml` | In a class | What it sets | Required | Default |
|---|---|---|---|---|
| `fetch` (`path`, `fresh-for`) | `freshFor()` | when a call is due again, by path, first match wins; a duration or `forever` | no | none: always due |
| `stale-if-low` | `staleIfLow()` | when only the reserve is left, how old saved data a due read may use | no | never |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/endpoints/annotations/">&larr; Annotations</a>
<a href="/steward/how-calls-are-counted/">How Calls Are Counted &rarr;</a>
</nav>
