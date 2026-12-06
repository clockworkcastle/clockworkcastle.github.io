---
title: 'Testing'
permalink: /steward/testing/
nav_order: 8
parent: 'Steward'
---

# Testing

{% raw %}
So your app's tests never call a real API, keep the count in memory and turn the start-up check off.

<div class="tabs-begin"></div>

#### In application.yaml

```yaml
steward:
  store: memory
  catch-up-on-start: false
```

#### By Hand

With a fixed clock, too:

```java
Steward steward = new Steward(List.of(new ScoresAllowance()), new MemoryAllowanceStore(),
        Clock.fixed(tenAm, ZoneOffset.UTC));
steward.said("scores-api", 52L, 1000L, null);   // as if the API said 52 left
```

<div class="tabs-end"></div>

### Recommended Values

| In `application.yaml` | Without Spring | What it sets | Default |
|---|---|---|---|
| `steward.store: memory` | `new MemoryAllowanceStore()` | keep the count in memory | the database |
| `steward.catch-up-on-start: false` | – | don't ask the APIs at start-up | `true` |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/monitoring/">&larr; Monitoring</a>
<a href="/steward/reference/">Reference &rarr;</a>
</nav>
