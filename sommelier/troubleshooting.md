---
title: 'Troubleshooting'
permalink: /sommelier/troubleshooting/
nav_order: 4
parent: 'Sommelier'
---

# Troubleshooting

{% raw %}
When something's wrong, Sommelier says so and stops before reading anything: a run that can't finish changes nothing,
and the old rules stay. A config with mistakes fails listing every one of them:

```
Config problems in sommelier.edn:
- :source needs :table, :basket and :item (or a :query)
- :min-support must be above 0 and at most 1
```

| Message | Usually means | What to do |
|---|---|---|
| `:db` must be a JDBC URL string or a next.jdbc db-spec map | `:db` is missing, or its environment variable is empty | Set `:db`, or the variable it reads |
| Environment variable SOMMELIER_DB_URL is not set | An `#env` names a variable that isn't set | Set it where Sommelier runs (cron's environment is not your shell's) |
| `:source` is missing | No `:source` in the config | Map your columns, or give a `:query` |
| `:source` needs `:table`, `:basket` and `:item` (or a `:query`) | A column mapping is incomplete | Add what's missing |
| `:source` takes either `:query` or `:table`/`:basket`/`:item`, not both | Both ways are in the config | Keep one |
| `:source` names may only use letters, digits, _ and one schema dot | A name that isn't a plain table or column | Fix the name; for anything more, use a `:query` |
| `:window-days` needs `:source :date` (or set `:window-days nil`) | A window with no date column | Add `:date`, or read everything |
| With `:window-days`, `:query` needs exactly one ? for the cut-off date | The query has no `?`, or more than one | Put one `?` where the date is compared |
| `:min-support` must be above 0 and at most 1 | A share out of range | Use a share, such as `0.01` for 1% |
| `:min-confidence` must be between 0 and 1 | A share out of range | Use a share, such as `0.2` for 20% |
| `:max-size` must be a whole number, 2 or more | Too small, or not a whole number | Use 2 or more |
| `:window-days` must be a positive whole number | Zero, negative, or not a whole number | Use a number of days, or `nil` |
| `:date-type` must be `:timestamp` or `:text` | Another value | Use one of the two |
| `:output :table` may only use letters, digits, _ and one schema dot | A name that isn't a plain table | Fix the name |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/sommelier/usage/as-a-library/">&larr; As A Library</a>
<a href="/sommelier/limitations/">Limitations &rarr;</a>
</nav>
