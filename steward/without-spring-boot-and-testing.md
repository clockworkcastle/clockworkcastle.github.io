---
title: 'Without Spring Boot, and testing'
permalink: /steward/without-spring-boot-and-testing/
nav_order: 14
parent: 'Steward'
---

# Without Spring Boot, and testing

{% raw %}
```java
AllowanceRepository saved = new AllowanceRepository(JdbcClient.create(dataSource));   // any database
saved.createTable();
Steward steward = new Steward(List.of(new TrainsAllowance()), saved);

Steward inMemory = new Steward(List.of(new TrainsAllowance()), new MemoryAllowanceStore());
```

In tests, pass a fixed clock: `new Steward(allowances, saved, Clock.fixed(tenAm, ZoneOffset.UTC))`.
{% endraw %}
