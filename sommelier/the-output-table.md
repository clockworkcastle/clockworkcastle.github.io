---
title: 'The output table'
permalink: /sommelier/the-output-table/
nav_order: 6
parent: 'Sommelier'
---

# The output table

{% raw %}
This table is Sommelier's public contract: columns are only ever added, never renamed or removed, without a major version.

| Column | Type | Meaning |
|---|---|---|
| `antecedent` | text (JSON array) | The "if" side, sorted: `["beer","chips"]` |
| `consequent` | text (JSON array) | The "then" side: `["nuts"]` |
| `antecedent_size` | integer | Items on the "if" side |
| `baskets` | integer | Baskets containing both sides |
| `support` | double | Share of baskets containing both sides |
| `confidence` | double | Of baskets with the antecedent, the share that also had the consequent |
| `lift` | double | How much more likely than chance (1 = no link) |
| `leverage` | double | Support minus what chance alone would give |
| `conviction` | double, nullable | How rarely the rule is wrong compared with chance; `NULL` when confidence is 1 |
| `generated_at` | text | When this run happened (ISO-8601, UTC) |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/sommelier/scheduling/">&larr; Scheduling</a>
<a href="/sommelier/what-the-numbers-mean/">What the numbers mean &rarr;</a>
</nav>
