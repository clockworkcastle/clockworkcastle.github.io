---
title: 'Without An Interface'
permalink: /steward/fetching/without-an-interface/
nav_order: 6
parent: 'Fetching'
grand_parent: 'Steward'
---

# Without An Interface

{% raw %}
Calls defined with `steward.call` (a [vendor SDK](/steward/apis/endpoints/#vendor-sdk)'s, or [Java's HttpClient](/steward/apis/endpoints/#javas-httpclient)) do
everything here too. What the annotations say is said with the builder, from your own code:

```java
fixtures = steward.call("scores-api", "fixtures")
        .fetch((String league) -> sdk.fixtures(league))
        .forEach(settings::leagues)                                   // @ForEach
        .staleAfter(Duration.ofHours(6))                              // @StaleAfter
        .saveWith((league, list) -> fixtureRepository.saveAll(list)); // @SaveWith

squad = steward.call("scores-api", "squad")
        .fetch((Long id) -> sdk.squad(id))
        .forEach(settings::teamIds).upTo(settings.clubCount())       // @ForEach values, atMost
        .after(fixtures)                                              // @ForEach after
        .stepByStep()                                                 // @StepByStep
        .staleAfter(Duration.ofDays(1))
        .saveWith((id, s) -> squadSaver.save(id, s));
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

And used the same ways:

```java
fixtures.read("PL", () -> fixtureRepository.findByLeague("PL"));           // fetched only when it's stale
fixtures.readWithInfo("PL", () -> fixtureRepository.findByLeague("PL"));   // with how old it is
fixtures.evict("PL");                                                       // due now
steward.plan().add(fixtures.calls()).add(squad.calls()).estimate();        // "2 calls · 852 remaining · fits 426 times"
steward.plan().add(fixtures.calls()).add(squad.calls()).run();             // fixtures first, then the squads
```

| Method | Same as | What it says | Default |
|---|---|---|---|
| `.after(otherCall)` | `@ForEach(after)`{:.language-java .highlight} | its values come from what that call saves: a plan makes it first | – |
| `.forEach(() -> values)` | `@ForEach(values)`{:.language-java .highlight} | one call per value, asked each time they're needed | one call |
| `.has(arg -> …)` | `@SaveWith(has)`{:.language-java .highlight} | whether its data is still where it was saved: false makes it due | – |
| `.saveWith((arg, response) -> …)` | `@SaveWith`{:.language-java .highlight} | where the response goes: your code | not saved |
| `.stepByStep()` | `@StepByStep`{:.language-java .highlight} | a plan may make some of its calls, in order | all or none |
| `.staleAfter(arg -> …)` | a `StalenessPolicy` | when it goes stale, from its argument, asked first (null: as the rules say) | – |
| `.upTo(n)` | `@ForEach(atMost)`{:.language-java .highlight} | while its values aren't known yet, at most this many | – |

A `stale-after` rule in `application.yaml` names the call instead of a path:

```yaml
steward:
  allowances:
    scores-api:
      fetch:
        - call: fixtures
          stale-after: 30m
```
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/fetching/plans-from-endpoints/">&larr; Plans From Endpoints</a>
<a href="/steward/fetching/annotations/">Annotations &rarr;</a>
</nav>
