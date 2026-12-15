---
title: 'Install'
permalink: /quartermaster/install/
nav_order: 1
parent: 'Quartermaster'
---

# Install

{% raw %}
You need Java 25 and Maven. Quartermaster isn't published yet, so build it from source.

### Try The Template On Its Own

```bash
mvn spring-boot:run                           # a blank app on http://localhost:8600
```

It has Setup and Settings, and two pages of the kit: **Components** (`/ui/components`, the small pieces: inputs,
buttons, badges…) and **Templates** (`/ui/templates`, what's built from them: notifications, pop-ups, cards). Each piece
is shown live, with its code to copy. They're debug tools, so they're opened from Settings → Debugging → Template
Overlay, and a deployed app doesn't have them.

### Build An App On It

1. **Get the jar.** `mvn install` puts the template and its parent pom in your local Maven repository (`~/.m2`), where
   your apps find them; run it again after changing the template. With the template and your apps side by side under
   one folder with an aggregator `pom.xml`, one `mvn install` there builds the template first, then the apps. From
   GitHub, use JitPack (public repos) or GitHub Packages.
2. **Make it the app's parent,** in its `pom.xml`:

   ```xml
   <parent>
     <groupId>io.github.clockworkcastle</groupId>
     <artifactId>quartermaster-parent</artifactId>
     <version>0.4.0-SNAPSHOT</version>
     <relativePath />
   </parent>
   <artifactId>notes</artifactId>
   <name>Notes</name>
   <properties>
     <app.version>1.0.0</app.version>
     <app.upgradeUuid>a UUID of its own, made once</app.upgradeUuid>
   </properties>
   ```

   <sub>Example: [Notes](/quartermaster/#example)</sub>

   The parent brings the template, Spring Boot (web, Thymeleaf, JDBC, RestClient), SQLite, Flyway and springdoc, and
   builds the app ([Desktop And Packaging](/quartermaster/packaging/)). Or add `quartermaster` as an ordinary dependency and
   build it yourself.
3. **Start the app with it:**

   ```java
   @SpringBootApplication
   public class NotesApplication {
       public static void main(String[] args) {
           LocalApp.run(NotesApplication.class, args);   // listens on 127.0.0.1; desktop mode when run from its jar
       }
   }
   ```

   <sub>Example: [Notes](/quartermaster/#example)</sub>

4. **Say who the app is,** in `application.yaml` (every setting: [Application Settings](/quartermaster/configuration/settings/)):

   ```yaml
   local-app:
     name: Notes                     # title, top bar, messages; the data goes in Documents/Notes/notes.db
     publisher: yourname             # registry node yourname/notes; log in ~/.yourname/notes/app.log
     home: /notes                    # where the app opens once set up
   server:
     port: 8601
   ```

   <sub>Example: [Notes](/quartermaster/#example)</sub>

Then add the app's own pieces: its pages, tables and settings ([Usage](/quartermaster/usage/)).

---

Rules: [CLAUDE.md](https://github.com/clockworkcastle/quartermaster/blob/main/CLAUDE.md). How it's built: [docs/architecture.md](https://github.com/clockworkcastle/quartermaster/blob/main/docs/architecture.md). Why it's like this:
[docs/decisions.md](https://github.com/clockworkcastle/quartermaster/blob/main/docs/decisions.md). What it must do: [openspec/specs](https://github.com/clockworkcastle/quartermaster/blob/main/openspec/specs). Rebuilding it from its
specs: [docs/rebuild.md](https://github.com/clockworkcastle/quartermaster/blob/main/docs/rebuild.md). MIT licence.
{% endraw %}

<hr>
<nav style="display: flex; justify-content: space-between; gap: 1rem" aria-label="Previous and next pages">
<a href="/quartermaster/">&larr; Quartermaster</a>
<a href="/quartermaster/configuration/">Configuration &rarr;</a>
</nav>
