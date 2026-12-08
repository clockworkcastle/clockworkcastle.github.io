---
title: 'Steward'
permalink: /steward/
nav_order: 2
has_children: true
has_toc: false
---

<img src="/assets/logos/steward-wordmark.svg" alt="Steward" height="96">

[Steward on GitHub](https://github.com/clockworkcastle/steward){: .btn .btn-primary }

{% raw %}
*In a castle, the steward keeps the provisions and decides how they're shared out.* Steward is part of [Clockwork Castle](https://github.com/clockworkcastle).

**Start:** [Install](/steward/install/) · [APIs](/steward/apis/)<br>
**Guide:** [Usage](/steward/usage/) · [Fetching](/steward/fetching/) · [How Calls Are Counted](/steward/how-calls-are-counted/) ·
[Rate Limits](/steward/rate-limits/) · [Storage](/steward/storage/) · [Monitoring](/steward/monitoring/) · [Testing](/steward/testing/)<br>
**Reference:** [Warnings](/steward/reference/warnings/) · [Limitations](/steward/reference/limitations/) ·
[Example Projects](/steward/reference/example-projects/)

### Overview

#### What It Is

Steward is a lightweight Java library for managing the usage of strictly limited APIs. Describe an API's calls once,
and Steward knows every call your app can make: which are due, what they'll cost and whether they fit. It checks and
counts each one, and refetches your data only when it's due. Use it to:

- Stay within a free API tier, often restricted to a small number of requests a day or a month.
- Stop a billed API before you start paying, or before it gets too expensive.
- Keep a copy of an API's data fresh, in your own tables or cache, without spending calls you don't need to.

#### What It Isn't

Steward doesn't replace a gateway or a rate limiter. It won't:

- Protect your own API from too many requests. Use a gateway, such as
  [Spring Cloud Gateway](https://spring.io/projects/spring-cloud-gateway).
- Handle bursts or complex speed limits. Use a rate limiter, such as [Bucket4j](https://github.com/bucket4j/bucket4j).

### Features

- **[Endpoints](/steward/apis/endpoints/)** – an API described once, as a Spring HTTP interface: every call known, estimates
  worked out, data refetched only when due.
- **[Plans](/steward/usage/plans/)** – what work will cost before it runs, whether it fits and how many times.
- **[Confirmation](/steward/usage/confirmation/)** – whether to check with the person before costly work, and a smaller job if the
  whole won't fit.
- **[Priorities](/steward/usage/priorities/)** – less important work stops first when a limit runs low.
- **[Balance](/steward/usage/balance/)** – what's spent and remaining, in sync with the provider's own count.
- **[Calls](/steward/usage/calls/)** – the calls behind a cost, which are due now, and in what order.
- **[Usage Level](/steward/usage/usage-level/)** – Low, Medium or High: how many runs of a piece of work the allowance covers.
- **[Pooled Allowances](/steward/usage/pooled-allowances/)** – one key for everyone: who used what, a ceiling per person, and
  started work keeping what it needs.
- **[Actual Cost](/steward/usage/actual-cost/)** – what calls and runs really cost, learnt from the API's own count.
- **[Spare Capacity](/steward/usage/spare-capacity/)** – background work uses what would otherwise go unused.

### Modes

An allowance is one of two modes, set with its `mode` option; everything else works the same in both:

- **Individual** (the default) – one account, with nobody's share counted: a person's own key, or a service's key
  that nobody else uses.
- **[Pooled](/steward/usage/pooled-allowances/)** – one key shared by many people, each person's share counted and capped.

An app can mix them, one per allowance: a paid API's key shared by everyone (pooled), beside a free API's key that
only the app itself spends (individual).

### How It Works

Before a call, when your code [reads](/steward/fetching/reading/) through an endpoint:

1. **Due?** – was it fetched within its `@FreshFor`, and is your data still there? If so, your reader runs and no
   call is made.

Then, on every call:

1. **Check** – is there enough remaining at the call's priority? It asks the usage check first if the resource's count is
   old, and refuses the call, saying why, if not.
2. **Wait** – for a free slot, if the resource also has a speed limit.
3. **Send** – the request, untouched.
4. **Count** – from the response: the resource's own count, or your estimated cost. A refused call isn't counted, and
   anything that doesn't add up becomes a warning.
5. **Save** – for an endpoint, the response goes to your saver, and Steward notes when it was fetched, together.

When a limit runs low, less important work stops first: optional work at 30% remaining (configurable), then normal work at
the reserve. Essential work may spend everything.

One call, from your code to the API and back:

```mermaid
sequenceDiagram
    participant App as Your code
    participant S as Steward
    participant API as The API
    App->>S: a call (essential)
    S->>S: enough remaining at this priority?
    alt yes
        S->>API: the request
        API-->>S: the response + X-RateLimit-Remaining: 587
        S->>S: keep 587 (the API's own count)
        S-->>App: the response
    else no
        S-->>App: Steward.Refused: "1 call needed, 0 remaining until it resets"
    end
```

The whole picture: what's in Steward around that call, and where each part shows up.

```mermaid
flowchart LR
    subgraph App["Your app"]
        Work["Your work<br/>reads, plans, runs"]
        Screens["Your screens<br/>costs, confirmations, usage"]
        Data[("Your data<br/>tables or a cache")]
    end
    subgraph S["Steward"]
        Ends["Endpoints<br/>every call known, due or not"]
        Guard["Guard<br/>every call checked and counted"]
        Allow["Allowances<br/>limit, reserve, priorities, shares"]
        Before["Before work<br/>plans, confirmations, What Fits, breakdowns"]
        After["After work<br/>actual costs, history"]
        Watch["Watching<br/>warnings, forecast, usage level"]
    end
    API["The API"]
    Store[("Your database<br/>Steward's tables")]
    Ops["Metrics and<br/>/actuator/steward"]
    Work --> Ends --> Guard --> API
    API -- "the response and its own count" --> Guard
    Ends -- "your saver" --> Data
    Work --> Data
    Guard --> Allow
    Work --> Before
    Before --> Screens
    Guard --> After
    Allow --- Store
    After --- Store
    Ends --- Store
    Allow --> Watch
    After --> Watch
    Watch --> Screens
    Watch --> Ops
```

- **Endpoints** – the API's calls as an [interface](#define-the-apis-endpoints): which are due (Steward's note of what was fetched), what
  they cost, and your saver for each response.
- **Guard** – every call to an API ([its interface](/steward/apis/endpoints/), `HttpClient`, `spend` or `@Spends`) is checked
  before it's sent and counted from the response.
- **Allowances** – what each API gives, what's kept spare, which work stops [first](/steward/usage/priorities/), and in a
  [pooled allowance](/steward/usage/pooled-allowances/) each person's share.
- **Before work** – what it will [cost](/steward/usage/plans/), whether it fits, whether to [check with the person](/steward/usage/confirmation/), and
  [which calls it's made of](/steward/usage/calls/).
- **After work** – what runs [really cost](/steward/usage/actual-cost/), and each period as it ended.
- **Watching** – [warnings](/steward/reference/warnings/) when something doesn't add up or won't last, and how heavy your settings are
  as a [usage level](/steward/usage/usage-level/), for your screens, your metrics and [Actuator](/steward/monitoring/).

### Example

Every example in these docs is one football app calling an external API: a made-up **Football Scores API**, free for
1,000 calls a day.

- **Its responses** carry `X-RateLimit-*` headers saying what's remaining.
- **Its own Java library**, `ScoresSdk`, comes from the API's makers, for apps that would rather use it than call
  the API's endpoints ([Vendor SDK](/steward/apis/endpoints/#vendor-sdk)).
- **Football is only there for concrete numbers.** Swap in your own API (weather, maps, prices) and everything
  works the same.

| Endpoint | Gives | Costs |
|---|---|---|
| `GET /fixtures/{league}` | this week's fixtures | 1 call |
| `GET /results/{league}?page=` | last season's results, a page at a time | 1 call a page |
| `GET /teams/{id}/squad` | a team's players | 1 call |
| `GET /odds/{event}?markets=&regions=` | a fixture's odds | 1 call per market per region |
| `GET /matches/{id}/live` | a live match's score and minute | 1 call |
| `GET /matches/{id}/stats` | a live match's stats | 1 call |
| `GET /matches/{id}/events/{n}` | a goal, card or substitution's details | 1 call each |
| `GET /usage` | calls remaining today (read by the [allowance](/steward/apis/allowances/usage-headers/#not-in-a-header), not the interface) | free |

Described once as an [interface](#define-the-apis-endpoints), with where each call's values come from and where its response goes:

```java
@HttpExchange
public interface ScoresApi {

    @GetExchange("/fixtures/{league}")
    @ForEach(param = "league", values = "@settings.leagues()")           // one call per ticked league
    @FreshFor("6h")                                                      // fetched within 6 hours: not due
    @SaveWith("@fixtureRepository.saveAll(#response)")                  // where the response goes
    List<Fixture> fixtures(@PathVariable String league);

    @GetExchange("/results/{league}")
    @ForEach(param = "league", values = "@settings.leagues()")
    @Pages(param = "page", atMost = 5, until = "#response.page() >= #response.totalPages()")
    @At(Priority.OPTIONAL)                                               // only while plenty is left
    @FreshFor("forever")                                                 // last season never changes
    @SaveWith("@resultRepository.saveAll(#response.results())")
    Results results(@PathVariable String league, @RequestParam int page);

    @GetExchange("/teams/{id}/squad")
    @ForEach(param = "id", values = "@settings.teamIds()",               // known once fixtures are saved
             atMost = "@settings.clubCount()", after = "fixtures")        // until then: up to every club
    @StepByStep                                                           // a plan may make some, in order
    @FreshFor("1d")
    @SaveWith("@squadSaver.save(#id, #response)")
    Squad squad(@PathVariable long id);

    @GetExchange("/odds/{event}")
    @ForEach(param = "event", values = "@fixtureRepository.upcomingIds()", after = "fixtures")
    @With(param = "markets", value = "@settings.markets()")              // the same for every call
    @With(param = "regions", value = "@settings.regions()")
    @Cost("#markets.size() * #regions.size()")                           // known before the call
    @FreshFor("10m")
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
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<span></span>
<a href="/steward/install/">Install &rarr;</a>
</nav>
