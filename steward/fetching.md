---
title: 'Fetching'
permalink: /steward/fetching/
nav_order: 5
parent: 'Steward'
has_children: true
---

# Fetching

{% raw %}
With the API's calls [described as an interface](/steward/apis/endpoints/#define-the-apis-endpoints), Steward knows every call your app can make: which are due,
what they'll cost and whether they fit, so estimates need no counts or costs from you, and "fetched" and "saved" stay
in step, wherever you keep the data. Your code calls `scoresApi.fixtures("PL")` as usual; the `Endpoints` bean reads,
and plans take its calls. Here's the [example](/steward/#example)'s whole interface, with Steward's annotations: what's true of
each endpoint ([APIs](/steward/apis/endpoints/#define-the-apis-endpoints)), and which calls your app makes and where their responses go (this
section):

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

These are Steward's annotations, added to the methods of Spring's interface, as `@Cacheable` or `@Transactional` are
added to a method: Spring reads its own (the path, the parameters) and Steward reads its own. Without them, the
interface is a plain Spring client whose calls are still checked and counted.

```java
endpoints.read(ScoresApi::fixtures, "PL", () -> fixtures.findByLeague("PL"));   // fetches first only if due
steward.plan().add(endpoints.calls(ScoresApi::fixtures)).estimate();           // "2 calls · 902 remaining · fits 451 times"
```
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/planning/actual-cost/">&larr; Actual Cost</a>
<a href="/steward/fetching/when-its-due/">When It's Due &rarr;</a>
</nav>
