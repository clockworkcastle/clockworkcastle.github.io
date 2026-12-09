---
title: 'API Keys'
permalink: /steward/apis/api-keys/
nav_order: 2
parent: 'APIs'
grand_parent: 'Steward'
---

# API Keys

{% raw %}
A key is never in a file, and never in Steward's tables. Read it from wherever your app keeps it (here `settings`, your
app's settings), on each call, so a changed key is used straight away. Steward's note of what was fetched leaves it
out: the key isn't one of an endpoint's parameters, and a parameter named `key`, `apiKey`, `api_key` or `token` is
left out anyway.

<div class="tabs-begin"></div>

### HTTP Interface

Add an interceptor to the client that sets the key on each request:

<div class="tabs-begin"></div>

#### In Spring Boot

A configurer bean adds it to the group's client:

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

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

#### Without Spring Boot

Add it to the `RestClient` the interface is built on, beside Steward's:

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

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

<div class="tabs-end"></div>

Use a header whenever the API takes one. A key in the address (`?apiKey=`) ends up in logs along the way, such as
your own app's, a proxy's and the API's, so send it there only when the API accepts nothing else, and never log
request addresses. Then the interceptor adds it to the address instead:

```java
(request, body, execution) -> {
    URI withKey = UriComponentsBuilder.fromUri(request.getURI())
            .queryParam("apiKey", settings.apiKey("scores-api")).build(true).toUri();
    return execution.execute(new HttpRequestWrapper(request) {
        @Override
        public URI getURI() {
            return withKey;
        }
    }, body);
}
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

### Java HttpClient

A Java HttpClient has no interceptors, so your class adds the key as it builds each request. Give it your app's
settings, and set the key in its `send`:

```java
private String send(String path) {
    HttpRequest request = HttpRequest.newBuilder(URI.create(BASE + path))
            .header("X-Api-Key", settings.apiKey("scores-api"))                     // read on each call
            .build();
    try {
        return http.send(request, BodyHandlers.ofString()).body();
    } catch (IOException | InterruptedException e) {
        throw new IllegalStateException(e);
    }
}
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

Only if the API takes the key nowhere but the address (see the HTTP Interface tab): `URI.create(BASE + path + "?apiKey=" + settings.apiKey("scores-api"))`.

### Vendor SDK

Give the SDK the key the way it asks for one, usually when you build it:

<div class="tabs-begin"></div>

#### In Spring Boot

```java
@Bean
ScoresSdk scoresSdk(SettingsService settings) {
    return ScoresSdk.builder().apiKey(settings.apiKey("scores-api")).build();   // stands in for the API's own SDK
}
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

#### Without Spring Boot

```java
ScoresSdk sdk = ScoresSdk.builder().apiKey(settings.apiKey("scores-api")).build();   // stands in for the API's own SDK
```

<div class="code-source">Example: <a href="/steward/#example">Football Scores API</a></div>

<div class="tabs-end"></div>

A key given when the SDK is built is read once: when it changes, build the SDK again. If the SDK can take the key on
each call, pass it there instead, and a changed key is used straight away.

<div class="tabs-end"></div>
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/steward/apis/endpoints/">&larr; Endpoints</a>
<a href="/steward/apis/allowances/">Allowances &rarr;</a>
</nav>
