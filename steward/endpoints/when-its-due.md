---
title: 'When It''s Due'
permalink: /steward/endpoints/when-its-due/
nav_order: 2
parent: 'Endpoints'
grand_parent: 'Steward'
---

# When It's Due

{% raw %}
A call is due when it's never been fetched, when it was fetched longer ago than its path's `fresh-for`, or when its
`has` check says the data is gone. A path with no rule is always due. Freshness that needs logic, such as "a past
season never changes", is a `FreshnessPolicy` bean, asked before the rules.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/endpoints/each-calls-values/">&larr; Each Call's Values</a>
<a href="/steward/endpoints/keeping-the-data/">Keeping The Data &rarr;</a>
</nav>
