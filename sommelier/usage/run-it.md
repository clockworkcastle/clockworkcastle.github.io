---
title: 'Run It'
permalink: /sommelier/usage/run-it/
nav_order: 1
parent: 'Usage'
grand_parent: 'Sommelier'
---

# Run It

{% raw %}
<div class="code-tabs-begin"></div>

```bash
cp sommelier.example.edn sommelier.edn        # then edit it
export SOMMELIER_DB_URL='jdbc:postgresql://localhost:5432/shop?user=reader&password=...'
java -jar target/sommelier.jar run            # prints how many baskets it read and rules it wrote
```

<div class="code-source">Example: <a href="/sommelier/#example">A Made-Up Shop</a></div>

#### Commands

| Command | What it does |
|---|---|
| `demo` | Makes the example shop in `sommelier-demo.db`, and prints its strongest rules |
| `run` | Runs once, then stops |
| `--config FILE` | Reads another config file (`sommelier.edn` by default) |
| `--help` | Shows the commands |

<div class="code-tabs-end"></div>

Then run it every day from the scheduler you already have, which knows about retries, alerts and time zones:

<div class="tabs-begin"></div>

### Cron

```bash
0 3 * * *  java -jar /opt/sommelier/sommelier.jar run --config /etc/sommelier.edn     # every night at 03:00
```

<div class="code-source">Example: <a href="/sommelier/#example">A Made-Up Shop</a></div>

### Kubernetes CronJob

```yaml
schedule: "0 3 * * *"                         # every night at 03:00
command: ["java", "-jar", "/app/sommelier.jar", "run"]
```

<div class="code-source">Example: <a href="/sommelier/#example">A Made-Up Shop</a></div>

There's no container image yet: build one with the jar in it.

### Airflow

Run the same command from a `BashOperator`, or from a `KubernetesPodOperator` with your own image.

<div class="tabs-end"></div>

In a Java or Clojure app, call it from your own scheduled job instead ([As A Library](/sommelier/usage/as-a-library/)).
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/sommelier/usage/">&larr; Usage</a>
<a href="/sommelier/usage/read-the-rules/">Read The Rules &rarr;</a>
</nav>
