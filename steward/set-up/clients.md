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
each is checked before it runs, and counted after. For an API, connect its HTTP client where you can: only the
client sees each response's usage headers. In Spring Boot, `steward` below is the bean the jar gives you: ask for it
in a constructor.

<div class="tabs-begin"></div>

### RestClient

Add Steward to the client once:

```java
RestClient scores = restClientBuilder
        .requestInterceptor(new AllowanceInterceptor(steward, "scores-api", 1))   // 1 call each
        .build();

scores.get().uri("/fixtures/{league}", "PL").retrieve().body(Fixtures.class);   // checked, sent, counted
```

### Java's HttpClient

Wrap it once. It's still an `HttpClient`, and every request is checked and counted, `sendAsync` too:

```java
HttpClient scores = new AllowanceHttpClient(HttpClient.newHttpClient(), steward, "scores-api", 1);   // 1 call each
scores.send(request, BodyHandlers.ofString());                            // checked, sent, counted
```

### Database

A free database plan's reads: wrap each query in `spend`, and count the rows it really read.

```java
List<Result> rows = steward.spend("football-db", 100,                    // up to 100 rows checked first
        () -> repo.results(team), List::size);                            // then the rows it read are counted
```

### AI Model

An AI model's tokens: wrap each call in `spend`, and count the tokens the response says it used (Spring AI here).

```java
ChatResponse r = steward.spend("ai-tokens", 2_000,                       // up to 2,000 tokens checked first
        () -> chat.prompt().user(question).call().chatResponse(),
        res -> res.getMetadata().getUsage().getTotalTokens());           // then the tokens it used are counted
```

### Annotations

Put Steward on a method, not on a client: mark a Spring bean's method with `@Spends`, and every call to it is checked
and counted, whatever it uses inside (any client, a repository, an email sender). A call that throws spends nothing.

```java
@Spends(resource = "scores-api", cost = 1)
public Fixtures fixtures(String league) { ... }   // checked, run, counted
```

### Anything Else

Any other code that makes a call (a vendor's SDK, Jersey, OkHttp): wrap each call in `spend`. A reactive `WebClient`
only with `.block()` inside `spend`, as it counts when the call returns.

```java
Fixtures f = steward.spend("scores-api", 1, () -> sdk.fixtures("PL"));    // checked, run, counted
```

<div class="tabs-end"></div>

Each needs an [allowance](/steward/set-up/allowances/) of its own: `football-db` in reads a day, `ai-tokens` in tokens a month.

### Arguments

What the client and `spend` take.

| In code | What it sets | Required | Default |
|---|---|---|---|
| `resource` | which allowance the calls spend (such as `"scores-api"`) | yes | – |
| `cost` | what each call costs, until the API says (such as `1`) | yes | – |
| `spend(resource, most, call, cost)` | the cost worked out from the response (such as `List::size`, the tokens used) | no | the given cost |

### Annotations

| Annotation | What it sets | Required | Default |
|---|---|---|---|
| `@Spends(resource = "scores-api")` | which allowance the method's calls spend | yes | – |
| `@Spends(cost = 1)` | what each call costs | no | 1 |
| `@Spends(priority = Priority.OPTIONAL)` | the method's own priority ([Priorities](/steward/usage/priorities/)) | no | the caller's, else `NORMAL` |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/set-up/allowances/usage-headers/">&larr; Usage Headers</a>
<a href="/steward/set-up/refused-calls/">Refused Calls &rarr;</a>
</nav>
