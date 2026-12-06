---
title: 'A jump in the count'
permalink: /steward/how-calls-are-counted/a-jump-in-the-count/
nav_order: 5
parent: 'How calls are counted'
grand_parent: 'Steward'
---

# A jump in the count

{% raw %}
When the API's count falls well beyond what Steward counted since its last answer (more than 10, or 5% of the
limit), Steward warns and logs it:

```
The API's count fell 100 more than our 1 call since its last answer: is another app using this key?
```

The usual cause is the same key in another program: a laptop and a server, a test script, a colleague. Give each its
own key if the API allows.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/how-calls-are-counted/when-the-api-refuses-a-call/">&larr; When the API refuses a call</a>
<a href="/steward/rate-limits/">Rate limits &rarr;</a>
</nav>
