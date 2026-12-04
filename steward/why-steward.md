---
title: 'Why Steward'
permalink: /steward/why-steward/
nav_order: 1
parent: 'Steward'
---

# Why Steward

{% raw %}
### The problem

Your app uses an API with a free allowance, say 1,000 calls a day. The API answers calls in the order they come. So
a background job can use up the day, and then the call you actually needed fails.

#### Example: a football API

Every example in these docs is one football app using a made-up **Football Scores API**: 1,000 calls a day, free. Its answers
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

Here, the call that fails would be the live score of the match you're watching, because a background job fetching
last season's results used up the day first.

### What Steward does

Steward sits in your app, between your code and the API, and decides what the allowance is spent on:

- **Before each call**, it checks there's enough left. If not, it refuses the call and says why. Nothing is sent.
- **Important work goes first.** Some calls are kept spare for essential work, and optional work stops first.
- **After each call**, it reads what the API says is left. The API's count always wins.
- **Before you start something**, it estimates the cost: "following a match costs about 132 calls, 6 more fit today".

One call, from your code to the API and back:

```mermaid
sequenceDiagram
    participant App as Your code
    participant S as Steward
    participant API as Football Scores API
    App->>S: GET /matches/42/live (essential)
    S->>S: enough left at this priority?
    alt yes
        S->>API: the request
        API-->>S: the answer + X-RateLimit-Remaining: 587
        S->>S: keep 587 (the API's own count)
        S-->>App: the answer
    else no
        S-->>App: Steward.Refused: "1 calls needed, 0 left until it resets"
    end
```

It's small: one jar, Spring only, and two tables in your database (or none: it can keep its count in memory).

### What it isn't

It doesn't protect **your** server from too many requests (that's a gateway's job), and it doesn't share one
allowance between several machines.

It isn't a rate limiter either. [Bucket4j](https://github.com/bucket4j/bucket4j) limits how fast *you* let calls
through, by rules you set, and can share them across machines (Redis, a database): use it for that. Steward is a
lightweight library for a quota **someone else controls**: an API's free tier, a hosted database's reads, an AI
model's tokens. It takes the provider's own count, keeps some back for what matters, and tells you what's left and
what your next job will cost.

*Why the name?* In a castle, the steward kept the provisions and decided how they were shared out.
{% endraw %}
