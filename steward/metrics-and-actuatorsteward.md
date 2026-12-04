---
title: 'Metrics and /actuator/steward'
permalink: /steward/metrics-and-actuatorsteward/
nav_order: 15
parent: 'Steward'
---

# Metrics and /actuator/steward

{% raw %}
**Metrics:** in an app with Micrometer (Spring Boot's), each allowance becomes meters tagged with its `resource`, ready
for a Grafana dashboard and alerts:

| Meter | What it is |
|---|---|
| `steward.left`, `steward.spent`, `steward.limit` | this period |
| `steward.available` (tag `priority`) | what work at each priority may still spend |
| `steward.refused` | calls refused: too little left, or too fast |
| `steward.warnings` | how many warnings there are now |

**An endpoint:** in an app with Spring Boot Actuator, `/actuator/steward` shows every allowance now, and
`/actuator/steward/{resource}` one. It's read-only, and like any Actuator endpoint it's only served once you expose it:

```yaml
management:
  endpoints:
    web:
      exposure:
        include: steward
```
{% endraw %}
