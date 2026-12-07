---
title: 'Usage Level'
permalink: /steward/usage/usage-level/
nav_order: 10
parent: 'Usage'
grand_parent: 'Steward'
---

# Usage Level

{% raw %}
To show a person how heavy their settings are on an allowance ("High Usage"), give Steward what one run costs and your
own bands, in runs per period. Steward answers the level and a line; the words and colours are yours.

```java
Level l = steward.level("odds-api", 23, Level.Bands.of(60, 25));   // a followed match: 23 credits
l.kind();    // HIGH (60 or more a month is LOW, 25 or more MEDIUM, fewer HIGH)
l.times();   // 21
l.text();    // "about 21 a month at 23 credits each"

steward.level(FOLLOWED_MATCH, refreshes, settings, Level.Bands.of(10, 5));   // at a run's likely cost
```

- **A run that costs nothing** is LOW.
- **Inside `Steward.as`** on a pooled allowance with a per-user limit, it's the person's limit that's covered.

To know whether an allowance will last the period, `steward.forecast("odds-api")` gives when it would run out at the
rate spent so far (`runsOutAt`, null when it lasts or it's too early to tell) and what the period would spend in all.
The same shows as a [warning](/steward/reference/warnings/) once it's heading for empty.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/spare-capacity/">&larr; Spare Capacity</a>
<a href="/steward/usage/what-work-calls/">What Work Calls &rarr;</a>
</nav>
