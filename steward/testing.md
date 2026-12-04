---
title: 'Testing'
permalink: /steward/testing/
nav_order: 12
parent: 'Steward'
---

# Testing

{% raw %}
In your app's tests, keep the count in memory and turn the start-up check off, so no real API is called:

```yaml
steward:
  store: memory
  catch-up-on-start: false
```

Or build one by hand, with a fixed clock:

```java
Steward steward = new Steward(List.of(new ScoresAllowance()), new MemoryAllowanceStore(),
        Clock.fixed(tenAm, ZoneOffset.UTC));
steward.said("scores-api", 52L, 1000L, null);   // as if the API said 52 left
```
{% endraw %}
