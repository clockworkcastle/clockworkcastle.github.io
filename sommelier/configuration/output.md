---
title: 'Output'
permalink: /sommelier/configuration/output/
nav_order: 3
parent: 'Configuration'
grand_parent: 'Sommelier'
---

# Output

{% raw %}
The table the rules go to, made if it isn't there:

<div class="code-tabs-begin"></div>

```clojure
{:output {:table "sommelier_rules"}}
```

<div class="code-source">Example: <a href="/sommelier/#example">A Made-Up Shop</a></div>

#### Options

| Option | What it sets | Required | Default |
|---|---|---|---|
| `:output :table` | the table the rules go to, with its schema if it has one | no | `sommelier_rules` |

<div class="code-tabs-end"></div>

Its columns are Sommelier's promise to your app: they're only ever added, never renamed or removed.

| Column | Type | What it is |
|---|---|---|
| `antecedent` | Text (a JSON array) | The "if" side, sorted: `["pasta","pasta sauce"]` |
| `antecedent_size` | Integer | How many items are on the "if" side |
| `baskets` | Integer | How many baskets have both sides |
| `confidence` | Double | Of the baskets with the antecedent, the share that also had the consequent |
| `consequent` | Text (a JSON array) | The "then" side: `["parmesan"]` |
| `conviction` | Double, or `NULL` | How rarely the rule is wrong compared with chance; `NULL` when confidence is 1 |
| `generated_at` | Text | When the run happened (ISO-8601, UTC) |
| `leverage` | Double | Support, less what chance alone would give |
| `lift` | Double | How much more likely than chance (1: no link) |
| `support` | Double | The share of baskets with both sides |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/sommelier/configuration/rules/">&larr; Rules</a>
<a href="/sommelier/usage/">Usage &rarr;</a>
</nav>
