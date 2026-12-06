---
title: 'Set up'
permalink: /steward/set-up/
nav_order: 2
parent: 'Steward'
has_children: true
---

# Set up

{% raw %}
Four steps, using the football app from [Example](/steward/#example). In a Spring Boot app, adding the jar gives you a
`Steward` bean (with its tables made in your database, or kept in memory if there isn't one): ask for it in a
constructor, like any other bean.

1. **[Allowances](/steward/set-up/allowances/)** – tell Steward about each API's limit.
2. **[Usage headers](/steward/set-up/usage-headers/)** – let Steward read what's left from the API's answers, so its count matches.
3. **[HTTP client](/steward/set-up/http-client/)** – connect it once, and every call is checked and counted.
4. **[Refused calls](/steward/set-up/refused-calls/)** – what your app does when there isn't enough left.

For anything that isn't a `RestClient` (another client, a database, an AI model), see [Other clients](/steward/set-up/other-clients/).
Not using Spring? See [Without Spring](/steward/set-up/without-spring/).
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/install/">&larr; Install</a>
<a href="/steward/set-up/allowances/">Allowances &rarr;</a>
</nav>
