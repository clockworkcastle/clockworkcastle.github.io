---
title: 'Other clients'
permalink: /steward/set-up/other-clients/
nav_order: 5
parent: 'Set up'
grand_parent: 'Steward'
---

# Other clients

{% raw %}
Anything that isn't a `RestClient`:

- **Java's own `HttpClient`** (`java.net.http`) – wrap it once. It's still an `HttpClient`, and every request is
  checked and counted, `sendAsync` too.
- **Any other client** (a vendor's SDK, `WebClient`, Jersey, OkHttp) – wrap each call in `spend`.

```java
HttpClient scores = new AllowanceHttpClient(HttpClient.newHttpClient(), steward, "scores-api", 1);   // 1 call each
scores.send(request, BodyHandlers.ofString());                            // checked, sent, counted

Fixtures f = steward.spend("scores-api", 1, () -> sdk.fixtures("PL"));    // GET /fixtures/PL: checked, run, counted
```
{% endraw %}
