---
title: 'When the API refuses a call'
permalink: /steward/how-calls-are-counted/when-the-api-refuses-a-call/
nav_order: 4
parent: 'How calls are counted'
grand_parent: 'Steward'
---

# When the API refuses a call

{% raw %}
Sometimes Steward thinks there's room and the API says no: another app used the rest, or the count drifted. Steward
doesn't count the refused call, and puts its count right straight away:

1. **From the refusal's usage headers** – if it has them.
2. **Else from the usage check** – if there is one.
3. **Else by sending nothing** – until the refusal's `Retry-After`, or the reset.

Which answers mean "used up" is the allowance's to say. By default it's a `429` whose `Retry-After` is more than a
minute away (a shorter one is a [rate limit](/steward/rate-limits/)'s). An API that says it differently names it:

```java
public boolean usedUp(int status, Long retryAfterSeconds) { return status == 401; }   // The Odds API's way
```
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/how-calls-are-counted/when-the-count-can-drift/">&larr; When the count can drift</a>
<a href="/steward/how-calls-are-counted/a-jump-in-the-count/">A jump in the count &rarr;</a>
</nav>
