---
title: 'Fetch'
permalink: /steward/usage/fetch/
nav_order: 3
parent: 'Usage'
grand_parent: 'Steward'
has_children: true
---

# Fetch

{% raw %}
With the API's calls [described as an interface](/steward/configuration/endpoints/#define-endpoints), Steward knows every call your app can make: which are due,
what they'll cost and whether they fit, so estimates need no counts or costs from you, and "fetched" and "saved" stay
in step, wherever you keep the data. Your code calls `scoresApi.fixtures("PL")` as usual; the `Endpoints` bean reads,
and plans take its calls. Here's the [example](/steward/#example)'s whole interface, with Steward's annotations: what's true of
each endpoint ([APIs](/steward/configuration/endpoints/#define-endpoints)), and which calls your app makes and where their responses go (this
section):

<div class="code-tabs-begin"></div>

```java
@HttpExchange
public interface ScoresApi {

    @GetExchange("/fixtures/{league}")
    @ForEach(param = "league", values = "@settings.leagues()")           // one call per ticked league
    @StaleAfter("6h")                                                      // due again once it's 6 hours old
    @SaveWith("@fixtureRepository.saveAll(#response)")                  // where the response goes
    List<Fixture> fixtures(@PathVariable String league);

    @GetExchange("/results/{league}")
    @ForEach(param = "league", values = "@settings.leagues()")
    @Pages(param = "page", atMost = 5, until = "#response.page() >= #response.totalPages()")
    @Importance(Priority.OPTIONAL)                                       // only while plenty is left
    @StaleAfter("forever")                                                 // last season never changes
    @SaveWith("@resultRepository.saveAll(#response.results())")
    Results results(@PathVariable String league, @RequestParam int page);

    @GetExchange("/teams/{id}/squad")
    @ForEach(param = "id", values = "@settings.teamIds()",               // known once fixtures are saved
             atMost = "@settings.clubCount()", after = "fixtures")        // until then: up to every club
    @StepByStep                                                           // a plan may make some, in order
    @StaleAfter("1d")
    @SaveWith("@squadSaver.save(#id, #response)")
    Squad squad(@PathVariable long id);

    @GetExchange("/odds/{event}")
    @ForEach(param = "event", values = "@fixtureRepository.upcomingIds()", after = "fixtures")
    @With(param = "markets", value = "@settings.markets()")              // the same for every call
    @With(param = "regions", value = "@settings.regions()")
    @Cost("#markets.size() * #regions.size()")                           // known before the call
    @StaleAfter("10m")
    @SaveWith("@oddsRepository.save(#event, #response)")
    EventOdds odds(@PathVariable String event, @RequestParam List<String> markets, @RequestParam List<String> regions);

    // A live match: called directly while it's followed, as an action (Usage → Actions)
    @GetExchange("/matches/{id}/live")
    Live live(@PathVariable long id);

    @GetExchange("/matches/{id}/stats")
    Stats stats(@PathVariable long id);

    @GetExchange("/matches/{id}/events/{n}")
    MatchEvent event(@PathVariable long id, @PathVariable int n);
}
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

#### Annotations

| Annotation | What it sets | Required | Default |
|---|---|---|---|
| `@ForEach(param, values, atMost, after)`{:.language-java .highlight} | one call per value (no `param`: each value's fields fill the parameters of the same names); `atMost` while not known yet; the call that makes them known | no | one call |
| `@SaveWith(value, has)`{:.language-java .highlight} | where the response goes; whether it's still there | no | not saved |
| `@StepByStep`{:.language-java .highlight} | a plan may make some of its calls, in order | no | all or none |
| `@With(param, value)`{:.language-java .highlight} | a parameter the same for every call | no | none |

The rest are explained with [Endpoints](/steward/configuration/endpoints/).

<div class="code-tabs-end"></div>

These are Steward's annotations, added to the methods of Spring's interface, as `@Cacheable` or `@Transactional` are
added to a method: Spring reads its own (the path, the parameters) and Steward reads its own. Without them, the
interface is a plain Spring client whose calls are still checked and counted.

```java
endpoints.read(ScoresApi::fixtures, "PL", () -> fixtures.findByLeague("PL"));   // fetches first only if due
steward.plan().add(endpoints.calls(ScoresApi::fixtures)).estimate();           // "2 calls · 902 remaining · fits 451 times"
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

Any endpoint can also be named by writing its call on a stand-in, which only records which one it is: the only way
for one with more than three parameters. The values `@ForEach` and `@With` give are placeholders:

```java
endpoints.calls(ScoresApi.class, api -> api.odds(null, null, null));                  // any number of parameters
endpoints.read(ScoresApi.class, api -> api.odds("ev-1", markets, regions), () -> saved.odds("ev-1"));
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/usage/plan/actual-cost/">&larr; Actual Cost</a>
<a href="/steward/usage/fetch/when-its-due/">When It's Due &rarr;</a>
</nav>
