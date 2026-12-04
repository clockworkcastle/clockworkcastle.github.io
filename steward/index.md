---
title: 'Steward'
permalink: /steward/
nav_order: 2
has_children: true
---

<img src="/assets/logos/steward-wordmark.svg" alt="Steward" height="96">

[Steward on GitHub](https://github.com/clockworkcastle/steward){: .btn .btn-primary }

{% raw %}
*Keeps the provisions and decides how they're shared out.* Part of [Clockwork Castle](https://github.com/clockworkcastle).

**This Java library manages your app's resources and priorities on strictly limited APIs, databases, AI tokens
and more, so the work that matters goes first.**

Free tiers are small: 1,000 calls a day, 500 credits a month. The API serves calls first come, first served, so a
background job can use up the day and the call that mattered fails. Steward decides what the allowance is spent on.

- **Checks every call before it's sent**, and refuses what won't fit, saying why.
- **Puts important work first.** Running low, optional work stops first.
- **Reads the API's own numbers** from its answers. They win over Steward's count.
- **Adds up what your app plans to do**: "249 calls · fits · 653 to spare".
- **Keeps a speed limit** if the API has one too: 10 calls a minute.
- **Guards any method** with `@Spends`: database queries, email, AI clients.
- **Warns** when its numbers and the API's disagree.
- **Shows its numbers** as Micrometer metrics and at `/actuator/steward`.

Small: one jar, no dependencies beyond Spring, two tables in your database (or none: memory).

Not a full rate limiter, and not for budgets shared between machines.
{% endraw %}
