---
title: 'Set up'
permalink: /steward/set-up/
nav_order: 2
parent: 'Steward'
has_children: true
has_toc: false
---

# Set up

{% raw %}
After [installing](/steward/install/), set up these four steps, and every call your app makes is checked and counted. In
Spring Boot, the jar already gives you a `Steward` bean: ask for it in any constructor. The examples use the football app from [Example](/steward/#example).

1. **[Allowances](/steward/set-up/allowances/)** – how much you may use of each API.
2. **[Usage headers](/steward/set-up/usage-headers/)** – read what's left from the API's answers.
3. **[HTTP client](/steward/set-up/http-client/)** – connect it once.
4. **[Refused calls](/steward/set-up/refused-calls/)** – what happens when there isn't enough left.

Then, only if you need them:

- **[Other clients](/steward/set-up/other-clients/)** – Java's own `HttpClient`, a vendor's SDK, `WebClient`.
- **[Any method: @Spends](/steward/set-up/any-method-spends/)** – check and count any Spring bean's method.
- **[Databases, AI tokens and more](/steward/set-up/databases-ai-tokens-and-more/)** – anything with a limit, not just an API.

Not using Spring? Declare your allowance [as a plain Java class](/steward/set-up/allowances/#as-a-plain-java-class); the rest is the same.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/install/">&larr; Install</a>
<a href="/steward/set-up/allowances/">Allowances &rarr;</a>
</nav>
