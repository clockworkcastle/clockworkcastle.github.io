---
title: 'Usage'
permalink: /steward/usage/
nav_order: 3
parent: 'Steward'
has_children: true
---

# Usage

{% raw %}
Using an API within its allowance: what each call may [spend](/steward/usage/spend/), [planning](/steward/usage/plan/) work before it runs,
[fetching](/steward/usage/fetch/) only what's due, and showing it all on your pages through the [web API](/steward/usage/web-api/).

#### How Calls Are Counted

Steward keeps its count right on its own. Read this when the numbers look wrong, or before you rely
on an API that doesn't send usage headers.

##### Where "Remaining" Comes From

Steward takes what's remaining from the best source it has:

- **[Usage Headers](/steward/configuration/allowances/usage-headers/)** (the example sends them) – every response says what's remaining, and Steward keeps that number, whatever
  the API charged for the call. After each call, Steward's count is the API's.
- **No headers** – Steward counts each call itself, from your estimated cost and [`charges()`](/steward/configuration/allowances/which-responses-cost/). That's a guess at
  how the API counts, and it can [drift](/steward/usage/#when-the-count-can-drift).
- **The [usage check](/steward/configuration/allowances/usage-check/)** (the example's `GET /usage`) – puts it right.

##### When The Count Can Drift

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

##### A Jump In The Count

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
<a href="/steward/configuration/storage/">&larr; Storage</a>
<a href="/steward/usage/spend/">Spend &rarr;</a>
</nav>
