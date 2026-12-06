---
title: 'Scheduling'
permalink: /sommelier/scheduling/
nav_order: 5
parent: 'Sommelier'
---

# Scheduling

{% raw %}
Sommelier is built to be run by the scheduler you already have:

```bash
# cron: every night at 03:00
0 3 * * *  java -jar /opt/sommelier/sommelier.jar run --config /etc/sommelier.edn
```

```yaml
# Kubernetes CronJob (the container image is on the roadmap)
schedule: "0 3 * * *"
command: ["java", "-jar", "/app/sommelier.jar", "run"]
```

Airflow: call the same command from a `BashOperator`, or from a `KubernetesPodOperator` once the image exists.

Sommelier has no scheduler of its own on purpose: yours already knows about retries, alerts and time zones. In a
Java or Clojure app, call the library from your own scheduled job instead (see below).
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/sommelier/configuration/">&larr; Configuration</a>
<a href="/sommelier/the-output-table/">The output table &rarr;</a>
</nav>
