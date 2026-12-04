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

**Contents:** [Why Steward](/steward/why-steward/) · [Install](/steward/install/) · [Set up](/steward/set-up/) ·
[Other clients and resources](/steward/other-clients-and-resources/) · [Configuration](/steward/configuration/) · [Usage](/steward/usage/) ·
[How calls are counted](/steward/how-calls-are-counted/) · [Rate limits](/steward/rate-limits/) · [Warnings](/steward/warnings/) ·
[Limitations](/steward/limitations/) · [Storage](/steward/storage/) · [Monitoring](/steward/monitoring/) · [Testing](/steward/testing/) · [Example projects](/steward/example-projects/)

### The example

Every example here is one football app using a made-up **Football Scores API**: 1,000 calls a day, free. Its answers
carry `X-RateLimit-*` headers saying what's left.

| Endpoint | Gives | Costs | The app keeps it |
|---|---|---|---|
| `GET /fixtures/{league}` | this week's fixtures | 1 call | in a cache, for an hour |
| `GET /results/{league}?season=&page=` | a season's results, a page at a time | 1 call a page | in its own table: a past season never changes |
| `GET /teams/{id}/squad` | a team's players | 1 call | in a cache, for a week |
| `GET /matches/{id}/live` | a live match's score and minute | 1 call | not kept: it's live |
| `GET /matches/{id}/stats` | a live match's stats | 1 call | not kept |
| `GET /matches/{id}/events/{n}` | a goal, card or substitution's details | 1 call each | not kept |
| `GET /usage` | calls left today | free | Steward reads it |

Following a live match refreshes `/live` and `/stats` every 2 minutes: 2 calls a refresh, plus 1 for each goal, card
or substitution.
{% endraw %}
