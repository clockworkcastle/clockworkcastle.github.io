---
title: 'Clients'
permalink: /steward/set-up/clients/
nav_order: 3
parent: 'Set Up'
grand_parent: 'Steward'
---

# Clients

{% raw %}
For calls that aren't an [API](/steward/set-up/api/) interface's: connect whatever makes them, once. Steward watches the calls **your app makes** (not calls coming in to it):
each is checked before it runs, and counted after. In Spring Boot, `steward` below is the bean the jar gives you: ask
for it in a constructor.

Connect the API's HTTP client where you can: only the client sees each response's usage headers, and every request
through it is counted.

<div class="tabs-begin"></div>

### RestClient

```java
RestClient scores = restClientBuilder
        .requestInterceptor(new AllowanceInterceptor(steward, "scores-api", 1))   // 1 call each
        .build();

scores.get().uri("/fixtures/{league}", "PL").retrieve().body(Fixtures.class);   // checked, sent, counted
```

### Java's HttpClient

Wrapped once, it's still an `HttpClient`, and every request is checked and counted, `sendAsync` too:

```java
HttpClient scores = new AllowanceHttpClient(HttpClient.newHttpClient(), steward, "scores-api", 1);   // 1 call each
scores.send(request, BodyHandlers.ofString());                            // checked, sent, counted
```

### Vendor SDK

A vendor's SDK, Jersey, OkHttp: wrap each call in `spend`. A reactive `WebClient` only with `.block()` inside
`spend`, as it counts when the call returns.

```java
Fixtures f = steward.spend("scores-api", 1, () -> sdk.fixtures("PL"));    // checked, run, counted
```

### Annotations

Or mark the method that makes the call. It's counted once per method call, at the cost you declare.

```java
@Spends(resource = "scores-api", cost = 1)
public Fixtures fixtures(String league) { ... }   // checked, run, counted
```

<div class="tabs-end"></div>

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
| `cost` | what each call costs, until the API says (such as `1`); after `most`, a function working it out from the response (such as nothing for an empty one) | yes |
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
<a href="/steward/set-up/api/">&larr; API</a>
<a href="/steward/set-up/refused-calls/">Refused Calls &rarr;</a>
</nav>
