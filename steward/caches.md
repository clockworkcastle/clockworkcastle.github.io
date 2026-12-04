---
title: 'Caches'
permalink: /steward/caches/
nav_order: 8
parent: 'Steward'
---

# Caches

{% raw %}
Timetables barely change: keep them, and refresh only when the allowance can spare it.

```java
Steward.Affordable a = steward.affordable("trains-api", 40, Priority.OPTIONAL);
if (a.yes()) refreshTimetables();                       // plenty left
if (a.useItOrLoseIt()) refreshTomorrowsTimetables();   // lots unused, and the reset is near
```

Steward doesn't cache: your app or Spring's `@Cacheable` does.

---
{% endraw %}
