---
title: 'Guard your HTTP client'
permalink: /steward/guard-your-http-client/
nav_order: 3
parent: 'Steward'
---

# Guard your HTTP client

{% raw %}
Do this once. Every request is then checked before it's sent, and every answer is read after.

```java
RestClient trains = restClientBuilder
        .requestInterceptor(new StewardGuard(steward, "trains-api", 1))   // 1 call each
        .build();

trains.get().uri("/departures/{station}", "LDS").retrieve().body(Board.class);   // checked, sent, counted
```

Another kind of client? Wrap the call instead: `steward.spend("trains-api", 1, () -> client.departures("LDS"))`.

A refused call throws `Steward.Refused` before anything is sent:

```
1 calls needed, 0 left (50 kept spare) until it resets
```
{% endraw %}
