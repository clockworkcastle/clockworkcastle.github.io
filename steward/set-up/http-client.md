---
title: 'HTTP client'
permalink: /steward/set-up/http-client/
nav_order: 3
parent: 'Set up'
grand_parent: 'Steward'
---

# HTTP client

{% raw %}
Add Steward to your `RestClient` once. It watches the calls **your app makes** (not calls coming in to it): every
request is checked before it's sent, and every answer is read after.

```java
RestClient scores = restClientBuilder
        .requestInterceptor(new AllowanceInterceptor(steward, "scores-api", 1))   // 1 call each
        .build();

scores.get().uri("/fixtures/{league}", "PL").retrieve().body(Fixtures.class);   // checked, sent, counted
```

Using Java's own `HttpClient`, or another client? See [Other clients](/steward/set-up/other-clients/). (Steward 0.1 called this
`StewardGuard`; that name still works until 1.0.)
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/set-up/usage-headers/">&larr; Usage headers</a>
<a href="/steward/set-up/refused-calls/">Refused calls &rarr;</a>
</nav>
