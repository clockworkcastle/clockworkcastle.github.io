---
title: 'Why Steward'
permalink: /steward/why-steward/
nav_order: 1
parent: 'Steward'
---

# Why Steward

{% raw %}
Free tiers are small: 1,000 calls a day, 500 credits a month. An API serves calls first come, first served, so a
background job can use up the day, and the call that mattered (the live score of the match you're watching) fails.
Steward decides what the allowance is spent on.

- **Checks every call before it's sent**, and refuses what won't fit, saying why.
- **Puts important work first.** Running low, optional work stops first.
- **Reads the API's own numbers** from its answers. They win over Steward's count.
- **Estimates what your app plans to do**: "about 132 calls · 6 more matches today".
- **Keeps to a rate limit** if the API has one too: 10 calls a minute.
- **Guards any method** with `@Spends`: database queries, email, AI clients.
- **Warns** when its numbers and the API's disagree.
- **Shows its numbers** as Micrometer metrics and at `/actuator/steward`.

Small: one jar, no dependencies beyond Spring, two tables in your database (or none: memory). Not a full rate
limiter, and not for budgets shared between machines.

**Who does what:**

| Your app | Steward |
|---|---|
| Declares the allowance and its actions | Keeps the count, across restarts |
| Guards its HTTP client once | Checks every call, reads every answer |
| Says what matters: live scores `ESSENTIAL`, last season's results `OPTIONAL` | Stops optional work first |
| Turns its settings into units: "every 2 min for 2 hours" = 60 refreshes | Adds it up, says if it fits, learns the real cost |
| Keeps the data it fetches (a cache) | Says when a refresh is worth it |
| Shows the cost lines and warnings | Writes them, number first |

Steward never reads your app's settings, so it works the same in every app.

*Why the name?* In a castle, the steward kept the provisions and decided how they were shared out.
{% endraw %}
