---
title: 'In memory'
permalink: /steward/storage/in-memory/
nav_order: 2
parent: 'Storage'
grand_parent: 'Steward'
---

# In memory

{% raw %}
```yaml
steward:
  store: memory
```

A restart forgets what was spent, so:

- **Steward catches up** from the API's next answer, or at start-up if the API has a usage check.
- **Until then, optional work waits.** Normal and essential work go on.

An API that says nothing about what's left is safest in the database.
{% endraw %}
