---
title: 'Storage'
permalink: /steward/storage/
nav_order: 6
parent: 'Steward'
has_children: true
---

# Storage

{% raw %}
Where Steward keeps its count of what's been spent:

- **[In your database](/steward/storage/in-your-database/)** – survives a restart. The default when the app has one.
- **[In memory](/steward/storage/in-memory/)** – nothing to set up, but a restart forgets.
- **[Somewhere else](/steward/storage/somewhere-else/)** – Redis, a file, another service.

In a Spring Boot app, pick with `steward.store` (`database` or `memory`). Without Spring, pass the store to `new Steward(...)`.
{% endraw %}
