---
title: 'When The Count Can Drift'
permalink: /steward/how-calls-are-counted/when-the-count-can-drift/
nav_order: 3
parent: 'How Calls Are Counted'
grand_parent: 'Steward'
---

# When The Count Can Drift

{% raw %}
Steward's count is only as good as what it can see. Where the number comes from after each response:

```mermaid
flowchart TD
    A[A response comes back] --> B{Usage headers?}
    B -->|yes| C["Keep the API's number<br/>(in sync)"]
    B -->|no| D["Count it ourselves:<br/>estimated cost and charges()"]
    D --> E["A guess at how the API counts<br/>(can drift)"]
    E --> F["Put right by the usage check:<br/>asked again when the number is 15 minutes old"]
    F --> C
```

What can put it out of step, and what puts it right:

| What happens | API sends usage headers | API sends none |
|---|---|---|
| The API doesn't charge for some responses (empty, errors, a free endpoint) | in sync: its header says so | drifts, unless `charges()` matches the API's rules |
| A call made without Steward (no interceptor on that client) | put right by the next counted response | put right by the next usage check |
| Another app uses the same key | put right by the next response, with a warning | put right by the next usage check |
| The day or month starts again | in sync | Steward starts again at the declared period |
| A restart, count kept in memory | the next response, or the usage check at start-up | the usage check at start-up |

An API with neither usage headers nor a usage check can only be counted by Steward. Give it the right `charges()`,
and keep its key to this app.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/how-calls-are-counted/which-responses-cost/">&larr; Which Responses Cost</a>
<a href="/steward/how-calls-are-counted/when-the-api-refuses-a-call/">When The API Refuses A Call &rarr;</a>
</nav>
