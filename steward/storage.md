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

- **[In Your Database](/steward/storage/in-your-database/)** – survives a restart. The default when the app has one.
- **[In Memory](/steward/storage/in-memory/)** – nothing to set up, but a restart forgets.
- **[Somewhere Else](/steward/storage/somewhere-else/)** – Redis, a file, another service.

Pick one with `steward.store` in `application.yaml`, or, [without Spring](/steward/set-up/allowances/#as-a-plain-java-class), pass it to
`new Steward(...)`.

#### Options

| In `application.yaml` | Without Spring | What it sets | Required | Default |
|---|---|---|---|---|
| `steward.store` | `new JdbcAllowanceStore(dataSource)`, `new MemoryAllowanceStore()` | where the count is kept: `database` or `memory` | no | the database, if there is one |
| `steward.create-tables` | `store.createTable()` | Steward makes its own tables; `false` if your migrations do | no | `true` |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/rate-limits/">&larr; Rate Limits</a>
<a href="/steward/storage/in-your-database/">In Your Database &rarr;</a>
</nav>
