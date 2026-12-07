---
title: 'Clients'
permalink: /steward/set-up/clients/
nav_order: 2
parent: 'Set Up'
grand_parent: 'Steward'
---

# Clients

{% raw %}
Connect whatever makes the calls, once. Steward watches the calls **your app makes** (not calls coming in to it):
each is checked before it runs, and counted after. In Spring Boot, `steward` below is the bean the jar gives you: ask
for it in a constructor.

### API

Connect its HTTP client where you can: only the client sees each response's usage headers, and every request through
it is counted.

<div class="tabs-begin"></div>

##### RestClient

```java
RestClient scores = restClientBuilder
        .requestInterceptor(new AllowanceInterceptor(steward, "scores-api", 1))   // 1 call each
        .build();

scores.get().uri("/fixtures/{league}", "PL").retrieve().body(Fixtures.class);   // checked, sent, counted
```

##### Java's HttpClient

Wrapped once, it's still an `HttpClient`, and every request is checked and counted, `sendAsync` too:

```java
HttpClient scores = new AllowanceHttpClient(HttpClient.newHttpClient(), steward, "scores-api", 1);   // 1 call each
scores.send(request, BodyHandlers.ofString());                            // checked, sent, counted
```

##### Vendor SDK

A vendor's SDK, Jersey, OkHttp: wrap each call in `spend`. A reactive `WebClient` only with `.block()` inside
`spend`, as it counts when the call returns.

```java
Fixtures f = steward.spend("scores-api", 1, () -> sdk.fixtures("PL"));    // checked, run, counted
```

##### Annotations

Or mark the method that makes the call. It's counted once per method call, at the cost you declare.

```java
@Spends(resource = "scores-api", cost = 1)
public Fixtures fixtures(String league) { ... }   // checked, run, counted
```

<div class="tabs-end"></div>

### Database

A free database plan's reads, or its queries a day.

<div class="tabs-begin"></div>

##### In Code

Check up to a most first, then count the rows it really read:

```java
List<Result> rows = steward.spend("football-db", 100,                    // up to 100 rows checked first
        () -> repo.results(team), List::size);                            // then the rows it read are counted
```

##### Annotations

Or mark a repository's method, at a fixed cost: one query each.

```java
@Spends(resource = "football-db", cost = 1)
public List<Result> results(String team) { ... }   // checked, run, counted
```

<div class="tabs-end"></div>

### AI Agent

An AI model's tokens: check up to a most first, then count the tokens the response says it used. For an agent that
calls tools, Spring AI's usage covers every model call in the loop, so one `spend` counts the whole run; an API a
tool calls is counted by its own client.

```java
ChatResponse r = steward.spend("ai-tokens", 2_000,                       // up to 2,000 tokens checked first
        () -> chat.prompt().user(question).call().chatResponse(),
        res -> res.getMetadata().getUsage().getTotalTokens());           // then the tokens it used are counted
```

A streamed response's tokens arrive only at its end, one of Steward's [limitations](/steward/reference/limitations/).

### Other

Anything else with a limit: texts or emails a day, money a month. Here, a text-message service.

<div class="tabs-begin"></div>

##### In Code

```java
MessageId id = steward.spend("texts", 1, () -> sms.send(to, text));   // checked, sent, counted
```

##### Annotations

```java
@Spends(resource = "texts", cost = 1)
public MessageId send(String to, String text) { ... }   // checked, sent, counted
```

<div class="tabs-end"></div>

Each needs an [allowance](/steward/set-up/allowances/) of its own: `football-db` in reads a day, `ai-tokens` in tokens a month,
`texts` a day.

### Arguments

In the order each call takes them:

| Call | 1st | 2nd | 3rd | 4th |
|---|---|---|---|---|
| `new AllowanceInterceptor(...)` | `steward` | `resource` | `cost` | |
| `new AllowanceHttpClient(...)` | `client` | `steward` | `resource` | `cost` |
| `steward.spend(...)` | `resource` | `cost` | `call` | |
| `steward.spend(...)`, the cost from the response | `resource` | `most` | `call` | `cost` |

| Argument | What it is | Required |
|---|---|---|
| `steward` | the `Steward` (in Spring Boot, the bean) | yes |
| `client` | the `HttpClient` it wraps | yes |
| `resource` | which allowance the calls spend (such as `"scores-api"`) | yes |
| `cost` | what each call costs, until the API says (such as `1`); after `most`, a function working it out from the response (such as `List::size`, or the tokens used) | yes |
| `most` | the most it may cost, checked before it runs (such as `100`) | yes |
| `call` | the work itself, such as `() -> sdk.fixtures("PL")` | yes |

### Annotations

| Annotation | What it sets | Required | Default |
|---|---|---|---|
| `@Spends(cost = 1)` | what each call costs | no | 1 |
| `@Spends(priority = Priority.OPTIONAL)` | the method's own [priority](/steward/usage/priorities/) | no | the caller's, else `NORMAL` |
| `@Spends(resource = "scores-api")` | which allowance the method's calls spend | yes | – |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/set-up/allowances/usage-headers/">&larr; Usage Headers</a>
<a href="/steward/set-up/refused-calls/">Refused Calls &rarr;</a>
</nav>
