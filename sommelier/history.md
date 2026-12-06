---
title: 'History'
permalink: /sommelier/history/
nav_order: 12
parent: 'Sommelier'
---

# History

{% raw %}
**v1 (2017–21)** was "market basket analysis as a service": a Clojure API with Auth0 sign-in, MongoDB storage, an SQS job queue, a scheduled task runner and Terraform for AWS. Clients pushed baskets to the API and fetched rules back. v2 replaced it in this repository; v1 is no longer published.

**v2 (2026)** is a clean rewrite as a small tool that runs on your own database. No accounts, queue, MongoDB or cloud infrastructure: one jar, one config file, one output table.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/sommelier/roadmap/">&larr; Roadmap</a>
<a href="/sommelier/developing/">Developing &rarr;</a>
</nav>
