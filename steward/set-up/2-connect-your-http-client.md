---
title: '2. Connect your HTTP client'
permalink: /steward/set-up/2-connect-your-http-client/
nav_order: 2
parent: 'Set up'
grand_parent: 'Steward'
---

# 2. Connect your HTTP client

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
