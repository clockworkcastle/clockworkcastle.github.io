---
title: 'Rate Limits'
permalink: /steward/apis/allowances/rate-limits/
nav_order: 2
parent: 'Allowances'
grand_parent: 'APIs'
---

# Rate Limits

{% raw %}
Some APIs limit speed as well as the total: 1,000 a day **and** 10 a minute. Declare it:

```java
public Pace pace() { return Pace.perMinute(10); }   // default: none
```

A call past the pace waits for the next free slot, up to a minute. One that would wait longer is refused:

```
Too fast: 10 calls a minute, the next can go in 40 s
```

- **Shorter waits** – `Pace.perMinute(10).waitingAtMost(Duration.ofSeconds(5))`.
- **Per second** – `Pace.perSecond(2)`.

It's a simple window, for one app. For bursts, several windows or retries, use a rate limiter such as Bucket4j
beside Steward.

### Options

| In `application.yaml` | In a class | What it sets | Required | Default |
|---|---|---|---|---|
| `pace` | `pace()` | a speed limit as well as the total (such as `10/minute`, `2/second`; `Pace.perMinute(10)`) | no | none |
| `pace-wait` | `.waitingAtMost(Duration)` | the longest a call waits for a free slot (such as `5s`) | no | a minute |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/apis/allowances/usage-headers/">&larr; Usage Headers</a>
<a href="/steward/spending/">Spending &rarr;</a>
</nav>
