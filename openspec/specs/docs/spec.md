# docs Specification

## Purpose
How every Clockwork Castle project's docs (its README, and the site pages built from it) are laid out and written, so
they all read the same.

## Requirements

### Requirement: A library's outline
A library's docs SHALL have these top-level sections, in order: Overview, Install, Configuration (the setup a reader
does, such as Endpoints, Allowances and Storage), Usage (what a reader does with it, a part per verb: Spend, Plan, Fetch), then Troubleshooting, what it takes to run it (Monitoring, Testing), Limitations and Example Projects. There SHALL be no Reference section: what a reader looks up sits where it's used.

Checked by: no test yet (a look at the site's sidebar)

#### Scenario: Steward
- **WHEN** Steward's docs are built
- **THEN** the sidebar reads Overview, Install, Configuration (Endpoints, Allowances, Storage), Usage (Spend, Plan, Fetch), Troubleshooting, Monitoring, Testing, Limitations, Example Projects

#### Scenario: A part of a page
- **WHEN** Usage Headers, Usage Check and Rate Limits are parts of Allowances
- **THEN** they're pages beneath Allowances, which links to each where a reader first meets it

#### Scenario: Settings beside their setup
- **WHEN** a setting changes how calls are counted (which responses cost, when the API refuses a call)
- **THEN** it's a page beneath Allowances, and how counting works in general is explained on the Usage page

### Requirement: Pages in the repo
A project's docs SHALL be separate pages in its own repo, not one long README: the README holds the Overview and
Install, then links to every page; each other page SHALL be its own file under `docs/`, one folder per top-level
section, named as on the site. The site SHALL be built from those files, page for page.

Checked by: no test yet

#### Scenario: Quartermaster
- **WHEN** a reader browses Quartermaster's repo on GitHub
- **THEN** Storage is `docs/configuration/storage.md`, linked from the README, and the site's `/quartermaster/configuration/storage/` is built from it

#### Scenario: A link between pages
- **WHEN** Storage links to Troubleshooting
- **THEN** the link works on GitHub (`../troubleshooting.md`) and on the site (`/quartermaster/troubleshooting/`)

### Requirement: The Overview
The Overview SHALL say what the project is and isn't, its features (each linked to its section), how it works on one
call in four short steps at most, and last the running example every later page uses.

Checked by: no test yet

#### Scenario: How it works
- **WHEN** a reader opens Steward's Overview
- **THEN** How It Works has four steps and no diagram of the whole picture

### Requirement: Troubleshooting, Limitations and Example Projects
Troubleshooting SHALL first say how the library tells you something's wrong and how to read it, then list every
warning and error with what it usually means and what to do;
Limitations SHALL say where it falls short and what to do instead; Example Projects SHALL list only real projects that
use it. Each SHALL be its own top-level page.

Checked by: no test yet

#### Scenario: A message in a table
- **WHEN** a table lists a warning or an error
- **THEN** its message is shown as it is, without quotes around it, and every cell starts with a capital letter

#### Scenario: Example Projects
- **WHEN** Steward's docs are built
- **THEN** Example Projects is a top-level page listing the Sports Betting Assistant, and the README links to it

### Requirement: A page's layout
Each page SHALL start with a lead sentence saying what it's for, its intro three sentences at most, then the
shortest code that does it, then the details in short paragraphs or lists. A choice between ways SHALL be a bulleted
list, "**Name** – what it's for", with the recommended one marked.

Checked by: no test yet

#### Scenario: Endpoints
- **WHEN** a reader opens Endpoints
- **THEN** it opens with what defining endpoints gives you, then lists "Spring HTTP interface (recommended)", "Java HttpClient" and "Vendor SDK"

### Requirement: Headings
Headings SHALL have a capital for every word, one to three words where they can be, except code and file names. A
step a reader does SHALL be named for the step: Define Endpoints, Register It, Call It.

Checked by: no test yet

#### Scenario: A tab's steps
- **WHEN** a reader opens the Vendor SDK tab of Endpoints
- **THEN** its headings are Define Endpoints, Annotations, Register It and Call It, all the same size as a page's Options

#### Scenario: Sizes on the site
- **WHEN** Register It (level 4) has In Spring Boot (level 5) beneath it
- **THEN** Register It is shown larger, in the same case: a heading is never smaller than one beneath it

### Requirement: Tabs only for one thing done several ways
Tabs SHALL be used only for the same thing done in different ways, one heading each inside `<!-- tabs -->` and
`<!-- /tabs -->`. Each tab SHALL be complete on its own (never "as in the other tab"), with nothing introducing the
tabs. Tabs MAY nest.

Checked by: no test yet

#### Scenario: Not a tab
- **WHEN** a feature is a different thing, not another way to do the same one (a one-off call, `@Spends`)
- **THEN** it's in the text or its own section, not a tab beside the ways

#### Scenario: Nested
- **WHEN** the Java HttpClient tab's Register It differs with and without Spring Boot
- **THEN** it holds two inner tabs, In Spring Boot and Without Spring Boot

#### Scenario: The top of a tab
- **WHEN** a tab opens with a heading (Define Endpoints)
- **THEN** it sits just under the tab buttons, with no heading space above it

### Requirement: The order of tabs
Tabs of the same kind SHALL be in the same order everywhere: HTTP Interface, Java HttpClient, Vendor SDK; In Spring
Boot, Without Spring Boot; In application.yaml, As A Spring Bean, As A Plain Java Class.

Checked by: no test yet

#### Scenario: Every page
- **WHEN** any page has tabs for the ways to call an API
- **THEN** they read HTTP Interface, Java HttpClient, Vendor SDK, in that order

### Requirement: Tested as documented
Everything the docs tell a reader to write SHALL be checked by a test that does it the same way, with the same
classes, annotations and calls; a way shown in tabs (with or without Spring Boot, each way to call an API) SHALL have a
test for each tab. When a test and the docs differ, both SHALL be changed together.

Checked by: no test yet (each project's own tests; its spec names them)

#### Scenario: Steward's three ways
- **WHEN** Endpoints shows an HTTP interface, a Java HttpClient and a vendor's SDK, each in Spring Boot and without
- **THEN** each of the six has a test doing it as shown, and Steward's spec names them

#### Scenario: What it needs
- **WHEN** the docs say an app without Spring Boot needs only spring-expression and spring-tx
- **THEN** a test runs it with only those on its class path

### Requirement: The running example
Every code sample SHALL use one running example with real values (never "foo" or "a value"), said once to be made up.
Prose SHALL say what a feature does in general terms; the example's own words (fixtures, odds) SHALL stay in code,
comments and numbers. A real app's names SHALL appear only in Example Projects.

Checked by: no test yet

#### Scenario: Steward's example
- **WHEN** the Example section is read
- **THEN** it says "Every example in these docs is one app calling a fictional football scores API, with a limit of 1,000 calls a day", then lists its endpoints

#### Scenario: A stand-in
- **WHEN** a sample needs a class the reader brings (a vendor's SDK)
- **THEN** it's named for the example (`ScoresSdk`), with a comment saying it stands in for the real one

### Requirement: Code samples
A code sample SHALL show the whole code, the same names in every tab (`ScoresApi` in each), and what a call returns in
a comment beside it. A sample of example code SHALL end with `<sub>Example: [Football Scores API](#example)</sub>`,
shown right-aligned in the code's box on the site.

Checked by: no test yet

#### Scenario: A result
- **WHEN** a sample reads an estimate
- **THEN** the line ends `// "5 calls · 902 remaining · fits 180 times"`

#### Scenario: The footer
- **WHEN** the Endpoints page shows the interface
- **THEN** "Example: Football Scores API" sits at the bottom right of its code box, linking to the example

### Requirement: One block per thing
Each thing a reader writes SHALL be its own code block, introduced by a line saying what to do with it ("First,
define the interface…", "Then implement it with your own class…"). A method whose body is one short line SHALL be
written on one line, its comment at the end of the line, not above it.

Checked by: no test yet

#### Scenario: An allowance class
- **WHEN** Allowances shows `ScoresAllowance`
- **THEN** each method is one line, such as `public long reserve() { return 50; }   // only essential work may spend these`

#### Scenario: The Vendor SDK tab
- **WHEN** a reader opens the Vendor SDK tab
- **THEN** the interface and `SdkScoresApi` are two blocks, each with its line, and each method of `SdkScoresApi` is one line

### Requirement: Annotations in the code
Annotations SHALL be shown on the code they apply to, with a short comment saying what an unusual one does there,
rather than in a separate sample.

Checked by: no test yet

#### Scenario: @CountFrom
- **WHEN** the Vendor SDK tab shows `@CountFrom`
- **THEN** it's on `odds` in the interface, with the comment "the SDK's result says what's remaining: follow it"

### Requirement: Reference tables
Settings, arguments and annotations SHALL be in a table under the example that uses them, headed Options, Arguments
or Annotations. Options and Annotations SHALL go A to Z by their first column; Arguments in the order they're passed.
A column with nothing in it SHALL be left out.

Checked by: no test yet

#### Scenario: Options
- **WHEN** a page has settings
- **THEN** a yaml box's Options columns are In `application.yaml`, What it sets, Required, Default; a class's Methods columns are Method, What it sets, Required, Default

#### Scenario: Annotations from two libraries
- **WHEN** a sample mixes Spring's annotations with Steward's
- **THEN** its Annotations table has a From column saying Spring or Steward

### Requirement: Options, Methods, Arguments
A table SHALL be named for what the reader writes: Options for configuration (`application.yaml`), Methods for methods
(a class's `limit()`, a builder's `.at(…)`, a result's `cost()`), Arguments for what is passed to one call, in order.

Checked by: no test yet

#### Scenario: An allowance
- **WHEN** Allowances shows the same settings in yaml and as a class
- **THEN** the yaml box's table is Options (`limit`, `reserve`) and the class's is Methods (`limit()`, `reserve()`)

#### Scenario: An action
- **WHEN** the `Action.of(...)` box explains what it takes and what can follow it
- **THEN** its tables are Arguments (resource, name, estimated cost, in order) and Methods (`.at(…)`, `.ranged()`, `.stepByStep()`)

### Requirement: A table with its code
A table that explains a code block (its Annotations, Arguments, Methods or Options)
SHALL be in that block's box, between `<!-- code-tabs -->` and `<!-- /code-tabs -->`: a switch of Code (or Config)
and each table's heading. Each box SHALL list only its own way's names, and a setting listed on another page SHALL be
linked, not listed again.

Checked by: no test yet

#### Scenario: The interface's annotations
- **WHEN** a reader opens the Java HttpClient tab of Endpoints
- **THEN** the interface's box reads Code and Annotations along its top, and Annotations shows the table in its place

#### Scenario: An allowance's options
- **WHEN** a reader opens Allowances' In application.yaml tab
- **THEN** its box reads Config and Options, listing `limit`, `reserve` and the rest by their yaml names; the Spring bean's and plain class's boxes read Code and Methods, listing `limit()`, `reserve()`

#### Scenario: Set elsewhere
- **WHEN** Priorities mentions the reserve and the 30% line
- **THEN** it links to the allowance's options rather than listing `reserve` and `optional-floor` again

#### Scenario: A call's arguments
- **WHEN** Register It shows `new AllowanceHttpClient(...)`, in Spring Boot and without
- **THEN** each of the two boxes has Code and Arguments

#### Scenario: A block on its own
- **WHEN** a code block has no table with it
- **THEN** it has the same bar with one tab, named for what it holds: Code (Java), Config (yaml), Output (plain text), or its language (SQL, XML, Shell); a Mermaid diagram has none

#### Scenario: How it looks
- **WHEN** a reader opens the box
- **THEN** Code and the tables' names are file tabs along its top, the chosen one joined to what's beneath it, with no gap between the code or table and its `Example:` footer

### Requirement: Defaults and values in tables
A default SHALL be written as the code a reader would write (`Priority.NORMAL`, not "normal"). Code in a table cell
SHALL be highlighted as code. An example value SHALL go in the What It Sets column ("such as `10/minute`").

Checked by: no test yet

#### Scenario: A priority
- **WHEN** the Annotations table lists `@Importance`
- **THEN** its default reads `Priority.NORMAL`

### Requirement: Wording
The docs SHALL use short sentences and plain British English: a "response", not an "answer"; "remaining", not
"left"; a product in plain words where it's a name, not code ("Java HttpClient"). No two things SHALL share a name,
and an estimate SHALL say it is one ("about 132 calls").

Checked by: no test yet

#### Scenario: A cost line
- **WHEN** a line shows a cost
- **THEN** the number comes first: "12 calls · 538 remaining"

### Requirement: Links and facts
Each fact SHALL be in one place, linked from anywhere else, with the link on the words that name it ("the
[priority](#priorities) it runs at"), never in brackets after them. Other projects' setup SHALL be left to their own
docs, and linked.

Checked by: no test yet

#### Scenario: A link
- **WHEN** a page mentions what a call costs in an allowance
- **THEN** the word "allowance" is the link, not "(see Allowances)"

### Requirement: How it is now
The docs SHALL say how the project works now: no version history ("0.1 called this…", "until 1.0"), and no "next,
see…" lines at the end of a page. What changed and when SHALL be in the changelog.

Checked by: no test yet

#### Scenario: A renamed annotation
- **WHEN** `@StewardCalls` is renamed `@StewardApi`
- **THEN** the docs show only `@StewardApi`, and the changelog says what changed

### Requirement: Diagrams
A diagram SHALL be Mermaid, only where a flow is easier seen than read, and readable on the site's dark pages.

Checked by: no test yet

#### Scenario: Priorities
- **WHEN** Priorities explains each priority's line
- **THEN** a left-to-right flowchart shows 1,000 → 300 → 50 → 0 remaining
