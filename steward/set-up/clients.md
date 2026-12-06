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

### RestClient

Add Steward to the client once:

```java
RestClient scores = restClientBuilder
        .requestInterceptor(new AllowanceInterceptor(steward, "scores-api", 1))   // 1 call each
        .build();

scores.get().uri("/fixtures/{league}", "PL").retrieve().body(Fixtures.class);   // checked, sent, counted
```

(Steward 0.1 called this `StewardGuard`; that name still works until 1.0.)

### Java's HttpClient

Wrap it once. It's still an `HttpClient`, and every request is checked and counted, `sendAsync` too:

```java
HttpClient scores = new AllowanceHttpClient(HttpClient.newHttpClient(), steward, "scores-api", 1);   // 1 call each
scores.send(request, BodyHandlers.ofString());                            // checked, sent, counted
```

### Any Other Client

A vendor's SDK, `WebClient`, Jersey, OkHttp, or something that isn't an API at all (a database, an AI model): wrap
each call in `spend`. The cost can come from the response, such as the rows read:

```java
Fixtures f = steward.spend("scores-api", 1, () -> sdk.fixtures("PL"));    // checked, run, counted

List<Result> rows = steward.spend("football-db", 100, () -> repo.results(team), List::size);   // up to 100: the rows read
```

### Any Method: @Spends

Put `@Spends` on a Spring bean's method, and every call to it is checked and counted. It works on a repository, an
email sender, an AI client. A call that throws spends nothing.

```java
@Spends(resource = "scores-api", cost = 1)
public Fixtures fixtures(String league) { ... }
```

### Arguments

What the client, `spend` and `@Spends` take, in code.

| In `application.yaml` | In code | What it sets | Default |
|---|---|---|---|
| – | `resource` (`"scores-api"`) | which allowance the calls spend | required |
| – | `cost` (`1`) | what each call costs, until the API says | required; `@Spends`: 1 |
| – | `spend(..., costOf)` (`List::size`) | the cost worked out from the response | the given cost |
| – | `@Spends(priority = ...)` | the method's own priority ([Priorities](/steward/usage/priorities/)) | the caller's, else `NORMAL` |
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/set-up/allowances/usage-headers/">&larr; Usage Headers</a>
<a href="/steward/set-up/refused-calls/">Refused Calls &rarr;</a>
</nav>
