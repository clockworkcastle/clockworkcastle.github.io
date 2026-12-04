---
title: 'Quick start'
permalink: /quartermaster/quick-start/
nav_order: 1
parent: 'Quartermaster'
---

# Quick start

{% raw %}
```
mvn spring-boot:run        # the template on its own: http://localhost:8600
mvn install                # put it in ~/.m2 for your apps
```

An app's whole `main`:

```java
@SpringBootApplication
public class NotesApplication {
    public static void main(String[] args) {
        LocalApp.run(NotesApplication.class, args);
    }
}
```
{% endraw %}
