---
title: 'Read The Rules'
permalink: /sommelier/usage/read-the-rules/
nav_order: 2
parent: 'Usage'
grand_parent: 'Sommelier'
---

# Read The Rules

{% raw %}
Your app reads the rules with plain SQL, strongest first:

```sql
SELECT consequent, confidence, lift
FROM sommelier_rules
WHERE antecedent = '["beer"]'
ORDER BY lift DESC
LIMIT 5;                                      -- ["crisps"] first: beer buyers often buy crisps
```

<div class="code-source">Example: <a href="/sommelier/#example">A Made-Up Shop</a></div>

**Lift above 1** is what you want for recommendations. Confidence alone can mislead: a rule that points at a very
popular item is often right, even with no real link. Worked out by hand on five baskets, `{beer chips nuts}`,
`{beer chips}`, `{beer nuts}`, `{chips}` and `{beer chips nuts}`:

| Rule | Support | Confidence | Lift | What it says |
|---|---|---|---|---|
| Beer → nuts | 0.6 | 0.75 | 1.25 | Beer buyers are 25% more likely than average to buy nuts |
| Chips → nuts | 0.4 | 0.5 | 0.83 | Chips buyers are less likely to buy nuts: not one to recommend |

A rule's support is the share of baskets with both sides together, as the measures' definitions say.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/sommelier/usage/run-it/">&larr; Run It</a>
<a href="/sommelier/usage/as-a-library/">As A Library &rarr;</a>
</nav>
