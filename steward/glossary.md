---
title: 'Glossary'
permalink: /steward/glossary/
nav_order: 7
parent: 'Steward'
---

# Glossary

{% raw %}
The words these docs use, each with where it's explained.

| Word | Means |
|---|---|
| **Action** | A kind of work your app does, as a class (`StewardAction`): what it costs, its priority, whether it can stop part way. See [Actions](/steward/usage/plan/work/#actions). |
| **Affordable** | Whether work fits what's remaining at its priority now. Part of an [estimate](/steward/usage/plan/plans/#estimate). |
| **Allowance** | How much of one API you may use, over what period (1,000 calls a day), and how Steward learns what's left. Its name (`scores-api`) is how everything else refers to it. See [Allowances](/steward/configuration/allowances/). |
| **Balance** | What's spent and remaining of an allowance, kept in step with the API's own count. See [Balance](/steward/usage/spend/balance/). |
| **Calls** | The list of calls behind a piece of work this time, each due or not, in order. See [Calls](/steward/usage/plan/work/#calls). |
| **Cost** | What one call or one run spends, from `@Cost`{:.language-java .highlight}, the API's headers or what Steward has learnt. See [Actual Cost](/steward/usage/plan/actual-cost/). |
| **Due** | A call whose data needs fetching: never fetched, stale, or missing where it's kept. See [When It's Due](/steward/usage/fetch/when-its-due/). |
| **Endpoint** | One of the API's calls, described as a method of an interface, so Steward knows when it's due and what it costs. See [Endpoints](/steward/configuration/endpoints/). |
| **Estimate** | Steward's one response to "can I afford this?": the cost, whether it's affordable, how many times it fits, and what to ask the person. See [Estimate](/steward/usage/plan/plans/#estimate). |
| **Fetch log** | Steward's record of when each call was last fetched (never the data itself), kept with its count. See [Fetch](/steward/usage/fetch/). |
| **Held** | A running piece of work keeping its likely cost aside, so other work can't spend it. See [Runs](/steward/usage/plan/actual-cost/#runs). |
| **Job** | An action with how many times it runs (`.times(n)`, `.every(...).over(...)`). See [Jobs](/steward/usage/plan/work/#jobs). |
| **Level** | None, Low, Medium or High: how many runs of a piece of work the allowance covers. See [Usage Level](/steward/usage/spend/balance/#usage-level). |
| **Plan** | Work you're about to do, added piece by piece and read before it runs. See [Plans](/steward/usage/plan/plans/). |
| **Pooled** | One key shared by many people, each person's share counted and, optionally, capped. The other mode is **individual**. See [Modes](/steward/#modes). |
| **Priority** | Essential, normal or optional: which work stops first when the limit runs low. See [Priorities](/steward/usage/spend/priorities/). |
| **Refused** | A call or piece of work Steward stopped before it was sent, because it wouldn't fit; it's never counted. See [When A Call Is Refused](/steward/usage/spend/when-a-call-is-refused/). |
| **Reserve** | The calls kept spare for essential work: normal work stops there, optional work earlier. See [Priorities](/steward/usage/spend/priorities/). |
| **Saver** | Your class that keeps an endpoint's response (`@SaveWith`{:.language-java .highlight}), and can say whether the data is still there. See [Keeping The Data](/steward/usage/fetch/keeping-the-data/). |
| **Spare capacity** | Calls that would go unused before the allowance resets, which background work may take. See [Spare Capacity](/steward/usage/spend/balance/#spare-capacity). |
| **Stale** | Saved data old enough to fetch again (`@Stale(after)`{:.language-java .highlight}), or made out of date by an action (`@Stale(on)`{:.language-java .highlight}). See [When It's Due](/steward/usage/fetch/when-its-due/). |
| **Usage check** | An API's own "how much is left" endpoint, which Steward asks to put its count right. See [Usage Check](/steward/configuration/allowances/usage-check/). |
| **Usage headers** | The response headers in which an API says what's remaining. See [Usage Headers](/steward/configuration/allowances/usage-headers/). |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/testing/">&larr; Testing</a>
<a href="/steward/limitations/">Limitations &rarr;</a>
</nav>
