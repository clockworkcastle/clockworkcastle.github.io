---
title: 'Configuration'
permalink: /sommelier/configuration/
nav_order: 4
parent: 'Sommelier'
---

# Configuration

{% raw %}
The config is an [EDN](https://github.com/edn-format/edn) file (`sommelier.edn` by default, `--config` to change). Write `#env "NAME"` to read a value from an environment variable, so passwords stay out of the file. See [`sommelier.example.edn`](https://github.com/clockworkcastle/sommelier/blob/main/sommelier.example.edn) for every option.

**Simple: map your columns**

```clojure
{:db #env "SOMMELIER_DB_URL"
 :source {:table "order_lines" :basket "order_id" :item "sku" :date "ordered_at"}}
```

**Advanced: your own query** (for joins and filters). Return columns named `basket` and `item`, with one `?` for the window's cut-off date:

```clojure
{:db #env "SOMMELIER_DB_URL"
 :source {:query "SELECT o.id AS basket, l.sku AS item
                  FROM orders o JOIN order_lines l ON l.order_id = o.id
                  WHERE o.status = 'complete' AND o.created_at >= ?"}}
```

| Option | Default | Meaning |
|---|---|---|
| `:window-days` | `90` | Only read baskets from the last N days. `nil` reads everything. |
| `:date-type` | `:timestamp` | How the cut-off is compared: a JDBC timestamp, or `:text` (ISO dates stored as text, common in SQLite). |
| `:min-support` | `0.01` | An item set must appear in at least this share of baskets. |
| `:min-confidence` | `0.2` | A rule must be right at least this share of the time. |
| `:max-size` | `3` | Largest item set; 3 allows rules like `{a b} → {c}`. |
| `:output :table` | `sommelier_rules` | Where the rules go. Created if missing. |

**Databases:** SQLite and PostgreSQL drivers are bundled. For others (MySQL, SQL Server, Oracle…) put their JDBC driver on the classpath:

```bash
java -cp sommelier.jar:mysql-connector-j.jar sommelier.main run
```

**Safety:** table and column names are checked (letters, digits, `_`, one schema dot) before they go into SQL. Use a **read-only user** and, for big shops, point Sommelier at a **read replica** so the batch never slows the live site. It needs write access only to its output table.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/sommelier/quick-start/">&larr; Quick Start</a>
<a href="/sommelier/scheduling/">Scheduling &rarr;</a>
</nav>
