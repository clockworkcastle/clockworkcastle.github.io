---
title: 'Estimates'
permalink: /steward/usage/estimates/
nav_order: 5
parent: 'Usage'
grand_parent: 'Steward'
---

# Estimates

{% raw %}
What work will cost before it runs, and whether it fits: for a button's label, or a job's check.

```java
int refreshes = 120 / 2;               // a 2-hour match, one refresh every 2 minutes: 60 refreshes (2 calls each)
String settings = "refresh 120 s";     // what the cost depends on: refreshing every 60 s would cost more

steward.estimate(FIXTURES, 5, null).text();                   // "5 calls · 902 remaining"
steward.estimate(LAST_SEASON, 40, null).text();               // "up to 40 calls · 652 remaining" (optional: above 30%)
steward.estimate(LIVE_MATCH, refreshes, settings).text();     // "about 132 calls · 902 remaining"
```

- **Units** – how many: here 60 refreshes, spread over the run, not 60 calls at once.
- **Settings label** – any text naming the settings the cost depends on, or `null`.
- **"Up to"** – a ranged action, at its most. **"About"** – the [actual cost](/steward/usage/actual-cost/) of recent runs.
- **Doesn't fit** – it reads "1000 calls needed, 902 remaining until it resets", and `estimate(...).fits()` is `false`.

For a single cost with no action: `steward.estimate("scores-api", 12).text()` gives "12 calls · 902 remaining".

### How Many More Fit

For a line like "you can do this about 6 more times today": what's remaining at the action's priority, divided by what
one run costs (the actual cost once there is one).

```java
steward.room(LIVE_MATCH, refreshes, settings).text();         // "about 6 more (132 calls each, 902 remaining)"
steward.room(LIVE_MATCH, refreshes, settings).times();        // 6
```

### A Day's Work

Before starting several jobs, check they all fit together:

```java
steward.plan("scores-api")
        .add(FIXTURES, 5).add(LAST_SEASON, 40)
        .add(LIVE_MATCH, refreshes, settings).add(LIVE_MATCH, refreshes, settings)
        .total().text();   // "309 calls · fits · 593 to spare"
```
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/confirmation/">&larr; Confirmation</a>
<a href="/steward/usage/pooled-allowances/">Pooled Allowances &rarr;</a>
</nav>
