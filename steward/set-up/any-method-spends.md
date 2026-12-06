---
title: 'Any method: @Spends'
permalink: /steward/set-up/any-method-spends/
nav_order: 5
parent: 'Set up'
grand_parent: 'Steward'
---

# Any method: @Spends

{% raw %}
Put `@Spends` on a Spring bean's method, and every call to it is checked and counted, as the HTTP client is. It works
on a repository, an email sender, an AI client. A call that throws spends nothing.

```java
@Spends(resource = "scores-api", cost = 1)
public Fixtures fixtures(String league) { ... }
```
{% endraw %}
