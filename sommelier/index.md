---
title: 'Sommelier'
permalink: /sommelier/
nav_order: 4
has_children: true
has_toc: false
---

<img src="/assets/logos/sommelier-wordmark.svg" alt="Sommelier" height="96">

[Sommelier on GitHub](https://github.com/clockworkcastle/sommelier){: .btn .btn-primary }

{% raw %}
*Knows what goes with what.* Sommelier is part of [Clockwork Castle](https://github.com/clockworkcastle).

**Start:** [Install](/sommelier/install/) · [Configuration](/sommelier/configuration/)<br>
**Guide:** [Usage](/sommelier/usage/) ([Run It](/sommelier/usage/run-it/) · [Read The Rules](/sommelier/usage/read-the-rules/) · [As A Library](/sommelier/usage/as-a-library/)) · [Troubleshooting](/sommelier/troubleshooting/)<br>
**More:** [Limitations](/sommelier/limitations/) · [Example Projects](/sommelier/example-projects/)

### Overview

#### What It Is

Sommelier finds which items go together in your own database, and writes the rules to a table your app reads with
plain SQL: "people who buy X also buy Y". Point it at your sales, or any other "baskets" of things, map a few columns,
and run it once a day. Use it for:

- **Shops** – frequently bought together, for shops with a developer but no data scientist.
- **Content sites** – articles read in the same visit.
- **Software products** – "teams that use feature X also use Y".
- **Anything else with baskets** – ingredients in recipes, tags on support tickets.

The rules are item to item: they need no profiles of the people buying, which keeps them simple and private.

#### What It Isn't

- **A service.** It runs on your data, on your schedule, and writes to your database; your data never leaves it.
- **A database extension.** It connects with an ordinary JDBC user, so it works on managed databases (AWS RDS, Google
  Cloud SQL, Azure, Supabase) where extensions such as [Apache MADlib](https://madlib.apache.org/) can't be installed.
- **A scheduler.** Run it from the one you already have: cron, a Kubernetes CronJob, Airflow, or your own app.
- **Real time.** Each run reads the last days' baskets and replaces the rules; between runs they stay as they are.

### Features

- **[Your Own Schema](/sommelier/configuration/source/)** – map your table's columns, or write your own query.
- **[A Rolling Window](/sommelier/configuration/rules/)** – only the last days' baskets, so runs stay fast and the rules follow what's selling now.
- **[Rules In A Table](/sommelier/configuration/output/)** – replaced in one transaction: your app sees the old rules or the new ones, never half.
- **[The Measures Done Right](/sommelier/usage/read-the-rules/)** – support, confidence, lift, leverage and conviction.
- **[A Library Too](/sommelier/usage/as-a-library/)** – call it from Clojure or Java, such as a Spring `@Scheduled` method.

### How It Works

On every run:

1. **Read** – the `basket, item` pairs from your database, from the last `window-days` days.
2. **Mine** – the [Apriori algorithm](https://en.wikipedia.org/wiki/Apriori_algorithm) finds the item sets in enough
   baskets, and turns them into rules.
3. **Write** – the rules replace the output table's contents, in one transaction.

```mermaid
flowchart LR
    A["Your database<br/>(orders)"] -->|read the last 90 days| B["Apriori:<br/>item sets → rules"]
    B -->|replace, in one transaction| C["The rules table"]
    C -->|plain SQL| D["Your app"]
```

The algorithm is well known. What Sommelier adds is everything around it: your schema, the rolling window, publishing
safely to a table, and the measures worked out correctly.

### Example

Every example in these docs is one made-up shop: 1,000 orders in which some items clearly go together (pasta and
sauce, nappies and wipes, beer and crisps). `java -jar sommelier.jar demo` makes it in `sommelier-demo.db`, for you to
open and explore. Its orders are in one table:

| Column | What it is |
|---|---|
| `order_id` | The order: one basket |
| `sku` | An item in it, such as `beer` |
| `ordered_at` | When it was ordered |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<span></span>
<a href="/sommelier/install/">Install &rarr;</a>
</nav>
