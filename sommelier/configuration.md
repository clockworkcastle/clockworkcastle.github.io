---
title: 'Configuration'
permalink: /sommelier/configuration/
nav_order: 2
parent: 'Sommelier'
has_children: true
has_toc: false
---

# Configuration

{% raw %}
A config file tells Sommelier where your baskets are, which rules to keep and where to write them. It's
[EDN](https://github.com/edn-format/edn), `sommelier.edn` by default (`--config` for another). `#env "NAME"` reads a
value from an environment variable, so passwords stay out of the file; [`sommelier.example.edn`](https://github.com/clockworkcastle/sommelier/blob/main/sommelier.example.edn)
has every option.

1. **[Source](/sommelier/configuration/source/)** – your database, and where the baskets are in it.
2. **[Rules](/sommelier/configuration/rules/)** – how far back to read, and which rules are strong enough to keep.
3. **[Output](/sommelier/configuration/output/)** – the table the rules go to.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/sommelier/install/">&larr; Install</a>
<a href="/sommelier/configuration/source/">Source &rarr;</a>
</nav>
