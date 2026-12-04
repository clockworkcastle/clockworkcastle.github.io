---
title: 'Monitoring'
permalink: /steward/monitoring/
nav_order: 12
parent: 'Steward'
---

# Monitoring

{% raw %}
### Metrics

In an app with Micrometer (Spring Boot's), each allowance becomes meters tagged with its `resource`, ready for a
dashboard and alerts:

| Meter | What it is |
|---|---|
| `steward.left`, `steward.spent`, `steward.limit` | this period |
| `steward.available` (tag `priority`) | what work at each priority may still spend |
| `steward.refused` | calls refused: too little left, or too fast |
| `steward.warnings` | how many warnings there are now |

### Actuator endpoint

In an app with Spring Boot Actuator, `/actuator/steward` shows every allowance now, and `/actuator/steward/{resource}`
one. It's read-only, and like any Actuator endpoint it's only served once you expose it:

```yaml
management:
  endpoints:
    web:
      exposure:
        include: steward
```
{% endraw %}
