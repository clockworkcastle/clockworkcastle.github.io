---
title: 'Install'
permalink: /steward/install/
nav_order: 1
parent: 'Steward'
---

# Install

{% raw %}
Steward is one jar, and needs only Java 25. It isn't on Maven Central yet:

1. **Clone** – this repo, and check out the `v0.6.0` tag.
2. **Build** – into your local Maven repository:

   ```
   mvn install
   ```

3. **Add** – it to your app:

   ```xml
   <dependency>
     <groupId>io.github.clockworkcastle</groupId>
     <artifactId>steward</artifactId>
     <version>0.6.0</version>
   </dependency>
   ```

### With Spring Boot

Spring Boot 4 apps get a `Steward` bean, set up for you: go on to [Set up](/steward/set-up/).

### Without Spring

In plain Java, Dropwizard, Quarkus or any other Java app, Steward's Spring dependencies are optional, so you get none of
them. Create the `Steward` yourself and keep it for the app's life:

```java
JdbcAllowanceStore saved = new JdbcAllowanceStore(dataSource);   // any DataSource, or new MemoryAllowanceStore()
saved.createTable();                                              // its tables, if they aren't there
Steward steward = new Steward(List.of(new ScoresAllowance()), saved);

HttpClient scores = new AllowanceHttpClient(HttpClient.newHttpClient(), steward, "scores-api", 1);
```

Your allowance is the same class as in [Declare an allowance](/steward/set-up/declare-an-allowance/), without `@Component`, and
everything in [Usage](/steward/usage/) works the same. Only Spring Boot apps get:

- **Allowances in `application.yaml`**
- **`@Spends`**
- **The 503** for a refused call
- **The Actuator endpoint**

Metrics work with any Micrometer registry ([Metrics](/steward/monitoring/#metrics)).
{% endraw %}
