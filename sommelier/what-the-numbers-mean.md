---
title: 'What the numbers mean'
permalink: /sommelier/what-the-numbers-mean/
nav_order: 7
parent: 'Sommelier'
---

# What the numbers mean

{% raw %}
With 5 baskets, `{beer chips nuts}`, `{beer chips}`, `{beer nuts}`, `{chips}`, `{beer chips nuts}`:

| Rule | Support | Confidence | Lift | Reading |
|---|---|---|---|---|
| beer → nuts | 0.6 | 0.75 | 1.25 | Beer buyers are 25% more likely than average to buy nuts |
| chips → nuts | 0.4 | 0.5 | 0.83 | Chips buyers are *less* likely to buy nuts: not a good recommendation |

**Lift above 1** is what you want for recommendations. Confidence alone can mislead: a rule pointing at a very popular item has high confidence even when there is no real link.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/sommelier/the-output-table/">&larr; The output table</a>
<a href="/sommelier/using-it-as-a-library/">Using it as a library &rarr;</a>
</nav>
