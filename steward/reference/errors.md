---
title: 'Errors'
permalink: /steward/reference/errors/
nav_order: 5
parent: 'Reference'
grand_parent: 'Steward'
---

# Errors

{% raw %}
A mistake in how Steward is set up stops the app as it starts, naming what's wrong, so it's never found later:

| Mistake | Message |
|---|---|
| two allowances with one name | "Two allowances are named scores-api" |
| an allowance with no limit or period | "steward.allowances.scores-api needs a limit and a period (day or month)" |
| a `@StaleAfter`{:.language-java .highlight} that isn't a duration | "ScoresApi.fixtures: @StaleAfter is a duration (6h, 30m, 1d) or forever, not often" |
| a `stale-after` that isn't a duration | "steward.allowances.scores-api.fetch /fixtures/**: stale-after is a duration (6h, 30m, 1d) or forever, not often" |
| an endpoint expression naming a missing method | "ScoresApi.fixtures: @ForEach values: no method leages() on bean settings" |
| `@ForEach after`{:.language-java .highlight} naming no method | "ScoresApi.squad: @ForEach after names no method of ScoresApi: fixturs" |
| two endpoint methods with one name and number of parameters | "ScoresApi.odds: two methods with 2 parameters; Steward needs each endpoint to be one method (rename one)" |

Asking about an allowance that isn't declared, such as `steward.balance("scores-ap")`, throws an
`IllegalArgumentException`: "No allowance declared for scores-ap".
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/reference/warnings/">&larr; Warnings</a>
<a href="/steward/reference/limitations/">Limitations &rarr;</a>
</nav>
