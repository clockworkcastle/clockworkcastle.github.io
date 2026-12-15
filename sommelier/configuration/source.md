---
title: 'Source'
permalink: /sommelier/configuration/source/
nav_order: 1
parent: 'Configuration'
grand_parent: 'Sommelier'
---

# Source

{% raw %}
Point it at your database, and either map your table's columns or write your own query:

<div class="tabs-begin"></div>

### Map Your Columns

<div class="code-tabs-begin"></div>

```clojure
{:db #env "SOMMELIER_DB_URL"                  ; jdbc:postgresql://replica:5432/shop?user=reader&password=...
 :source {:table "order_lines"                ; may include a schema: "shop.order_lines"
          :basket "order_id"                  ; what groups items into one basket
          :item "sku"                         ; the item
          :date "ordered_at"}}                ; for the rolling window
```

<div class="code-source">Example: <a href="/sommelier/#example">A Made-Up Shop</a></div>

#### Options

| Option | What it sets | Required | Default |
|---|---|---|---|
| `:db` | your database: a JDBC URL, or a next.jdbc db-spec map | yes | – |
| `:source :basket` | the column that groups items into one basket | yes | – |
| `:source :date` | the column the rolling window reads | with `:window-days` | – |
| `:source :item` | the item's column | yes | – |
| `:source :table` | the table, with its schema if it has one | yes | – |

<div class="code-tabs-end"></div>

### Your Own Query

For joins and filters. Return columns named `basket` and `item`, with one `?` for the window's cut-off date:

<div class="code-tabs-begin"></div>

```clojure
{:db #env "SOMMELIER_DB_URL"
 :source {:query "SELECT o.id AS basket, l.sku AS item
                  FROM orders o JOIN order_lines l ON l.order_id = o.id
                  WHERE o.status = 'complete' AND o.created_at >= ?"}}
```

<div class="code-source">Example: <a href="/sommelier/#example">A Made-Up Shop</a></div>

#### Options

| Option | What it sets | Required | Default |
|---|---|---|---|
| `:db` | your database: a JDBC URL, or a next.jdbc db-spec map | yes | – |
| `:source :query` | your own SQL, returning `basket` and `item`, with one `?` for the cut-off date | yes | – |

<div class="code-tabs-end"></div>

<div class="tabs-end"></div>

Use a **read-only user**, and for a big shop point it at a **read replica**, so a run never slows the live site. It
needs write access only to its output table. Table and column names are checked (letters, digits, `_` and one schema
dot) before they go into SQL; values always go in as parameters.

SQLite's and PostgreSQL's drivers are included. For another database (MySQL, SQL Server, Oracle…), put its JDBC driver
beside the jar:

```bash
java -cp sommelier.jar:mysql-connector-j.jar sommelier.main run
```
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/sommelier/configuration/">&larr; Configuration</a>
<a href="/sommelier/configuration/rules/">Rules &rarr;</a>
</nav>
