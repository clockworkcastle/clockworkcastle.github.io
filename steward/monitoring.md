---
title: 'Monitoring'
permalink: /steward/monitoring/
nav_order: 7
parent: 'Steward'
---

# Monitoring

{% raw %}
To watch the allowances from outside the app: on a dashboard, with alerts, or from an admin tool.

### Metrics

Each allowance becomes Micrometer meters tagged with its `resource`, ready for a dashboard and alerts. Spring Boot
sets them up; without it, bind them yourself: `new StewardMetrics(steward).bindTo(registry)`.

- **`steward.left`, `steward.spent`, `steward.limit`** – this period.
- **`steward.available`** (tag `priority`) – what work at each priority may still spend.
- **`steward.refused`** – calls refused: too little left, or too fast.
- **`steward.warnings`** – how many warnings there are now.

### Actuator Endpoint

In an app with Spring Boot Actuator, `/actuator/steward` shows every allowance now, `/actuator/steward/{resource}`
one, and `/actuator/steward/{resource}/{action}` the calls of an action your app declared a `Breakdown` bean for
([What Work Calls](/steward/usage/what-work-calls/); 404 when there's none). It's read-only, and like any Actuator endpoint it's only served once you expose it:

```yaml
management:
  endpoints:
    web:
      exposure:
        include: steward
```

### Recommended Values

| In `application.yaml` | In a class | What it sets | Default |
|---|---|---|---|
| `management.endpoints.web.exposure.include: steward` | – | serves the Actuator endpoint | not served |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/storage/your-own-migrations-flyway-liquibase/">&larr; Your Own Migrations (Flyway, Liquibase)</a>
<a href="/steward/testing/">Testing &rarr;</a>
</nav>
