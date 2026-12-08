---
title: 'Warnings'
permalink: /steward/reference/warnings/
nav_order: 4
parent: 'Reference'
grand_parent: 'Steward'
---

# Warnings

{% raw %}
Steward compares its own count with what the API says. When something doesn't add up, it adds a **warning**: a
sentence for a person, saying what looks wrong. Warnings never block a call; they're there so you can fix the cause.

Where to see them:

- **In code** – `steward.balance("scores-api").warnings()`.
- **Actuator** – `/actuator/steward`.
- **Metrics** – the `steward.warnings` meter.
- **[Quartermaster](https://github.com/clockworkcastle/quartermaster)** – under each API's usage bar.

A warning that starts "Possibly" is a guess from a pattern Steward has seen a few times; the others are what the
API said.

| Warning | Usually means | What to do |
|---|---|---|
| "The API says its limit is 500; declared 1000." | the declared limit is wrong | fix `limit()` |
| "Possibly calls cost about 2 calls each lately, not 1 as estimated." | the estimated cost is wrong | fix the cost in the client or action |
| "Possibly something else is using this key: …" | another program shares the key | give each program its own key |
| "No usage headers read in the last 20 responses: …" | `headers()` names the wrong ones | check the API's docs, fix `headers()` |
| "Possibly these headers are a rate limit's, not the allowance: …" | they're per-minute headers | name the day's or month's headers |
| "Not checked since the restart: …" | kept in memory, waiting for the API's count | nothing: it clears on the next response |
| "The API's count fell 100 more than our 1 call since its last response: …" | another app used some of the allowance | give each program its own key |
| "The API refused a call as its allowance is used up: nothing is sent until …" | the [API said no](/steward/reference/how-calls-are-counted/#when-the-api-refuses-a-call) | nothing: it clears at that time |
| "Couldn't read the API's count: its usage check failed, …" | the usage endpoint is down or `usage()` is wrong | check `usage()`; Steward counts on meanwhile |
| "At this rate it runs out around 24 Dec, 7 days before it resets." | spending faster than the allowance lasts (once a tenth of the period has gone) | spend less, or a bigger plan |
| "Possibly \"ScoresApi.odds\" costs about 8 credits, not 4 as its @Cost says." | an [endpoint](/steward/apis/endpoints/)'s `@Cost`{:.language-java .highlight} is wrong | fix the expression |
| "3 calls through scores-api's client today weren't any ScoresApi method" | code calls the API around the interface | call it through the interface |
| "ScoresApi.fixtures(PL) called 12 times today while fresh: read it from where it's saved" | code calls the API where it should [read](/steward/fetching/reading/) | `endpoints.read(...)`, or your own store |
| "Ran out on 4 of the last 7 days (around 18:10): about 1,400 calls a day would cover what was asked for." | the allowance keeps running out (3 or more of the last 7 periods) | a plan of about that size, or less work; it counts what was refused, so it may be a little low |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/reference/fetching-options/">&larr; Fetching Options</a>
<a href="/steward/reference/limitations/">Limitations &rarr;</a>
</nav>
