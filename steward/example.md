---
title: 'Example'
permalink: /steward/example/
nav_order: 2
parent: 'Steward'
---

# Example

{% raw %}
Every example in these docs is one football app using a made-up **Football Scores API**: 1,000 calls a day, free.

- **Its answers** carry `X-RateLimit-*` headers saying what's left.
- **Following a live match** refreshes `/live` and `/stats` every 2 minutes: 2 calls a refresh, plus 1 for each goal,
  card or substitution.
- **Football is only there for concrete numbers.** Swap in your own API (weather, maps, an AI model) and everything
  works the same.

| Endpoint | Gives | Costs | The app keeps it |
|---|---|---|---|
| `GET /fixtures/{league}` | this week's fixtures | 1 call | in a cache, for an hour |
| `GET /results/{league}?season=&page=` | a season's results, a page at a time | 1 call a page | in its own table: a past season never changes |
| `GET /teams/{id}/squad` | a team's players | 1 call | in a cache, for a week |
| `GET /matches/{id}/live` | a live match's score and minute | 1 call | not kept: it's live |
| `GET /matches/{id}/stats` | a live match's stats | 1 call | not kept |
| `GET /matches/{id}/events/{n}` | a goal, card or substitution's details | 1 call each | not kept |
| `GET /usage` | calls left today | free | Steward reads it |
{% endraw %}
