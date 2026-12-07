---
title: 'Balance'
permalink: /steward/usage/balance/
nav_order: 3
parent: 'Usage'
grand_parent: 'Steward'
---

# Balance

{% raw %}
What's been spent and what's remaining. These are Steward's own numbers, kept up to date from every response, so
reading them never calls the API. [Where the count comes from](/steward/how-calls-are-counted/) and
[what each warning means](/steward/reference/warnings/) are explained elsewhere.

```java
Steward.Balance b = steward.balance("scores-api");
b.remaining();   // 952
b.spent();       // 48
b.available();   // 902: remaining less the reserve
b.resetsAt();    // 2026-12-05T00:00:00Z
b.fromApi();     // true: "remaining" is the API's own count, not Steward's
b.warnings();    // anything that doesn't add up (Warnings)

steward.all();   // every allowance's balance, in the order declared
```

To ask the API itself now, call `steward.catchUp("scores-api")`. It asks the allowance's
[usage endpoint](/steward/how-calls-are-counted/where-remaining-comes-from/), if it has one, and the next balance shows the API's own count.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/actual-cost/">&larr; Actual Cost</a>
<a href="/steward/usage/confirmation/">Confirmation &rarr;</a>
</nav>
