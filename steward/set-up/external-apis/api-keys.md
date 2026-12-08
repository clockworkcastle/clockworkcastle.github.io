---
title: 'API Keys'
permalink: /steward/set-up/external-apis/api-keys/
nav_order: 1
parent: 'External APIs'
grand_parent: 'Set Up'
---

# API Keys

{% raw %}
A key is never in a file, and never in Steward's tables. Add it to each request as it's sent, from wherever your app
keeps it (such as a settings table), in a header or a query parameter. Steward's note of what was fetched leaves it
out: the key isn't one of the call's parameters, and a parameter named `key`, `apiKey`, `api_key` or `token` is left
out anyway.

<div class="tabs-begin"></div>

### HTTP Interface

**In Spring Boot**, add an interceptor to the group with a configurer bean:

```java
@Bean
RestClientHttpServiceGroupConfigurer scoresApiKey(SettingsService settings) {
    return groups -> groups.filterByName("scores-api").forEachClient((group, builder) ->
            builder.requestInterceptor((request, body, execution) -> {
                request.getHeaders().set("X-Api-Key", settings.apiKey("scores-api"));   // read on each call
                return execution.execute(request, body);
            }));
}
```

**Without Spring Boot**, add the same interceptor to the `RestClient` the interface is built on:

```java
RestClient client = RestClient.builder()
        .baseUrl("https://api.football-scores.example")
        .requestInterceptor(new AllowanceInterceptor(steward, "scores-api", 1))
        .requestInterceptor((request, body, execution) -> {
            request.getHeaders().set("X-Api-Key", settings.apiKey("scores-api"));       // read on each call
            return execution.execute(request, body);
        })
        .build();
```

### RestClient

**In Spring Boot**, add it to the bean:

```java
@Bean
RestClient scores(RestClient.Builder builder, Steward steward, SettingsService settings) {
    return builder.baseUrl("https://api.football-scores.example")
            .requestInterceptor(new AllowanceInterceptor(steward, "scores-api", 1))
            .requestInterceptor((request, body, execution) -> {
                request.getHeaders().set("X-Api-Key", settings.apiKey("scores-api"));   // read on each call
                return execution.execute(request, body);
            })
            .build();
}
```

**Without Spring Boot**, the same on `RestClient.builder()`:

```java
RestClient scores = RestClient.builder()
        .baseUrl("https://api.football-scores.example")
        .requestInterceptor(new AllowanceInterceptor(steward, "scores-api", 1))
        .requestInterceptor((request, body, execution) -> {
            request.getHeaders().set("X-Api-Key", settings.apiKey("scores-api"));       // read on each call
            return execution.execute(request, body);
        })
        .build();
```

### Java's HttpClient

`HttpClient` has no interceptors, so add it to each request. **In Spring Boot** and **without**, the same:

```java
HttpRequest request = HttpRequest.newBuilder(URI.create("https://api.football-scores.example/fixtures/PL"))
        .header("X-Api-Key", settings.apiKey("scores-api"))                     // read on each call
        .build();
scores.send(request, BodyHandlers.ofString());
```

### Vendor SDK

Give the SDK the key the way it asks for one, read when you build it or on each call. **In Spring Boot** and
**without**, the same:

```java
ScoresSdk sdk = ScoresSdk.builder().apiKey(settings.apiKey("scores-api")).build();
Fixtures f = steward.spend("scores-api", 1, () -> sdk.fixtures("PL"));
```

<div class="tabs-end"></div>

### In The Query

For a key in the query (`?apiKey=`), the interceptor wraps the request with the key added to its URI:

```java
(request, body, execution) -> {
    URI withKey = UriComponentsBuilder.fromUri(request.getURI())
            .queryParam("apiKey", settings.apiKey("odds-api")).build(true).toUri();
    return execution.execute(new HttpRequestWrapper(request) {
        @Override public URI getURI() { return withKey; }
    }, body);
}
```
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/set-up/external-apis/">&larr; External APIs</a>
<a href="/steward/set-up/external-apis/other-clients/">Other Clients &rarr;</a>
</nav>
