---
title: 'Install'
permalink: /steward/install/
nav_order: 2
parent: 'Steward'
---

# Install

{% raw %}
Steward is one jar, and needs only Java 25. In a Spring Boot 4 app it sets itself up; in any other Java app (plain
Java, Dropwizard, Quarkus) you create it in a few lines: [Without Spring](/steward/set-up/#without-spring). It keeps its count in two
tables in your database, or in memory.

It isn't on Maven Central yet. Build it into your local Maven repository: clone this repo, check out the `v0.2.0`
tag, and run

```
mvn install
```

Then add it to your app:

```xml
<dependency>
  <groupId>io.github.clockworkcastle</groupId>
  <artifactId>steward</artifactId>
  <version>0.2.0</version>
</dependency>
```

In a Spring Boot app you then have a `Steward` bean. Its Spring dependencies are optional, so an app without Spring
gets none of them. Using [Quartermaster](https://github.com/clockworkcastle/quartermaster)?
Steward is already included.
{% endraw %}
