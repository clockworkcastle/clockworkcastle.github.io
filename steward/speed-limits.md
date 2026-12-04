---
title: 'Speed limits'
permalink: /steward/speed-limits/
nav_order: 10
parent: 'Steward'
---

# Speed limits

{% raw %}
Some APIs limit speed as well as the total: 1,000 a day **and** 10 a minute. Declare it:

```java
public Pace pace() { return Pace.perMinute(10); }   // default: none
```

A call past the pace waits for the next free slot (up to a minute). One that would wait longer is refused:

```
Too fast: 10 calls a minute, the next can go in 40 s
```

Shorter waits: `Pace.perMinute(10).waitingAtMost(Duration.ofSeconds(5))`. Per second: `Pace.perSecond(2)`.

It's a simple window, for one app. For bursts, several windows or retries, use a full rate limiter such as
Resilience4j beside Steward. A `429 Too Many Requests` never counts against the allowance.

Protecting **your own** server from floods of requests is a gateway's job, not Steward's.
{% endraw %}
