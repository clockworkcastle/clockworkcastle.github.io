---
title: 'Allowance Tracking'
permalink: /steward/usage/allowance-tracking/
nav_order: 2
parent: 'Usage'
grand_parent: 'Steward'
---

# Allowance Tracking

{% raw %}
What's been spent, what's left and when it starts again: for a settings page, a status bar or a usage box.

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

These are plain reads: they never call the API. Where the count comes from is in
[How Calls Are Counted](/steward/how-calls-are-counted/), and what each warning means in [Warnings](/steward/reference/warnings/).
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/priorities/">&larr; Priorities</a>
<a href="/steward/usage/actions/">Actions &rarr;</a>
</nav>
