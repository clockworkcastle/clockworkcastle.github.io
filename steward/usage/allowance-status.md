---
title: 'Allowance Status'
permalink: /steward/usage/allowance-status/
nav_order: 2
parent: 'Usage'
grand_parent: 'Steward'
---

# Allowance Status

{% raw %}
What's been spent and what's left. These are plain reads: they never call the API.
[Where the count comes from](/steward/how-calls-are-counted/) and [what each warning means](/steward/reference/warnings/) are explained
elsewhere.

```java
Steward.Now now = steward.now("scores-api");
now.left();        // 952
now.spent();       // 48
now.available();   // 902: left less the reserve
now.resetsAt();    // 2026-12-05T00:00:00Z
now.fromApi();     // true: "left" is the API's own count, not Steward's
now.warnings();    // anything that doesn't add up (Warnings)

steward.all();     // every allowance, in the order declared
```
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/actions/">&larr; Actions</a>
<a href="/steward/usage/ask-first/">Ask First &rarr;</a>
</nav>
