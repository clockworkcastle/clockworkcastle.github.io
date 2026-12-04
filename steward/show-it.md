---
title: 'Show it'
permalink: /steward/show-it/
nav_order: 6
parent: 'Steward'
---

# Show it

{% raw %}
```java
Steward.Now now = steward.now("trains-api");
now.left();        // 588
now.spent();       // 412
now.available();   // 538: left less the reserve
now.resetsAt();    // 2026-12-05T00:00:00Z
now.fromApi();     // true: "left" is the API's own count

steward.all();     // every allowance, for a settings page
steward.estimate("trains-api", 12).text();   // "12 calls · 538 left"
```

In Spring MVC, turn `Steward.Refused` into a `503` with an `@ExceptionHandler`.
{% endraw %}
