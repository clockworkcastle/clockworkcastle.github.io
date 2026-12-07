---
title: 'In Memory'
permalink: /steward/storage/in-memory/
nav_order: 2
parent: 'Storage'
grand_parent: 'Steward'
---

# In Memory

{% raw %}
<div class="tabs-begin"></div>

### In application.yaml

```yaml
steward:
  store: memory
```

### Without Spring

```java
Steward steward = new Steward(allowances, new MemoryAllowanceStore());
```

<div class="tabs-end"></div>

A restart forgets what was spent, so:

- **Steward catches up** from the API's next response, or at start-up if the API has a usage check.
- **Until then, optional work waits.** Normal and essential work go on.

An API that says nothing about what's remaining is safest in the database.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/storage/in-your-database/">&larr; In Your Database</a>
<a href="/steward/storage/somewhere-else/">Somewhere Else &rarr;</a>
</nav>
