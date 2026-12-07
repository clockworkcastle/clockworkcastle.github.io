---
title: 'A Jump In The Count'
permalink: /steward/how-calls-are-counted/a-jump-in-the-count/
nav_order: 5
parent: 'How Calls Are Counted'
grand_parent: 'Steward'
---

# A Jump In The Count

{% raw %}
When the API's count falls well beyond what Steward counted since its last response (more than 10, or 5% of the
limit), Steward warns and logs it:

```
The API's count fell 100 more than our 1 call since its last response: is another app using this key?
```

The usual cause is the same key in another program: a laptop and a server, a test script, a colleague. Give each its
own key if the API allows.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/how-calls-are-counted/when-the-api-refuses-a-call/">&larr; When The API Refuses A Call</a>
<a href="/steward/rate-limits/">Rate Limits &rarr;</a>
</nav>
