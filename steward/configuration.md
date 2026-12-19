---
title: 'Configuration'
permalink: /steward/configuration/
nav_order: 2
parent: 'Steward'
has_children: true
has_toc: false
---

# Configuration

{% raw %}
After [installing](/steward/install/), tell Steward about each API your app calls, such as the Football Scores API in the
[example](/steward/#example) (not an API your app serves), and where to keep its count:

1. **[Endpoints](/steward/configuration/endpoints/)** – define the endpoints you use once, as an interface, register it and call it.
2. **[Allowances](/steward/configuration/allowances/)** – how much of each API you may use, its [usage headers](/steward/configuration/allowances/usage-headers/), and how long
   its calls go stale.
3. **[Storage](/steward/configuration/storage/)** – where Steward keeps its count: your database, memory, or somewhere else.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/install/">&larr; Install</a>
<a href="/steward/configuration/endpoints/">Endpoints &rarr;</a>
</nav>
