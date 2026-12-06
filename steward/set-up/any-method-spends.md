---
title: 'Any method: @Spends'
permalink: /steward/set-up/any-method-spends/
nav_order: 6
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

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/set-up/other-clients/">&larr; Other clients</a>
<a href="/steward/set-up/databases-ai-tokens-and-more/">Databases, AI tokens and more &rarr;</a>
</nav>
