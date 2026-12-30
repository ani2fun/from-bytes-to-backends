---
title: "Java Backend Engineering Roadmap"
summary: "The whole path behind this book: 47 units from a first Java program to Staff and Principal engineer. Each unit lists its lessons, the best resources, what to build, and how to tell when you're done. A self-assessment shows where to start."
essential: false
---

# Java Backend Engineering Roadmap

**Last updated:** 30 Dec 2026 · **Links checked:** 28 Dec 2026 ([details](#about-the-links))

This is the plan behind the book. It has 47 units (U39 comes in two parts), and it takes you from your first Java program to Senior, Staff and Principal engineer work. Phase 1 is a Java-only version of the boot.dev backend path, plus the computer science that path leaves out. The later phases go beyond it.

Each unit tells you four things:

- the lessons it contains, and what each one covers
- the best resources to learn from
- what to build
- how to tell when you're done

The chapters of this book are written from these units, one at a time. A lesson that is already in the book is a link.

---

## The path at a glance

Click a unit to jump to it. A star (★) marks an expert unit: expect it to take longer.

| Phase | Units |
| --- | --- |
| **[Phase 1](#phase-1-java-backend-foundations): Java backend foundations.** Goal: a job-ready backend developer | Five stages, below |
| [Stage 1: Java foundations](#stage-1-java-foundations-u01-u06) | [U01 Java from zero](#u01-java-from-zero) · [U02 Linux and Git](#u02-linux-git-and-how-programs-run) · [U03 Log analyzer](#u03-log-analyzer-build) · [U04 OOP and SOLID](#u04-oop-modern-java-and-solid) · [U05 Key-value store](#u05-key-value-store-build) · [U06 Functional Java and testing](#u06-functional-java-build-tools-and-testing) |
| [Stage 2: Algorithms, collections and an AI agent](#stage-2-algorithms-collections-and-an-ai-agent-u07-u14) | [U07 Complexity and arrays](#u07-complexity-arrays-and-two-pointers) · [U08 Hashing and binary search](#u08-hashing-prefix-sums-and-binary-search) · [U09 Lists, stacks and queues](#u09-linked-lists-stacks-queues-and-monotonic-structures) · [U10 Trees and heaps](#u10-trees-heaps-and-tries) · [U11 Java collections](#u11-java-collections-under-the-hood) · [U12 AI agent](#u12-ai-agent-build) · [U13 Graphs ★](#u13-graphs-and-backtracking) · [U14 Greedy and strings ★](#u14-greedy-intervals-strings-and-range-queries) |
| [Stage 3: Projects, operating systems and networking](#stage-3-projects-operating-systems-and-networking-u15-u21) | [U15 Site generator](#u15-site-generator-and-personal-project) · [C refresher](#c-refresher-before-u16) · [U16 Concurrency in the OS ★](#u16-cpu-scheduling-and-concurrency-in-the-os) · [U17 Virtual memory ★](#u17-virtual-memory-allocators-and-containers) · [U18 File systems ★](#u18-file-systems-and-async-io) · [U19 TCP](#u19-network-foundations-and-tcp) · [U20 DNS and HTTP clients](#u20-congestion-control-nat-dns-and-http-clients) · [U21 HTTP/2, HTTP/3 and TLS](#u21-http2-http3-tls-and-grpc-plus-the-pokedex-build) |
| [Stage 4: Databases](#stage-4-databases-u22-u25) | [U22 Core SQL](#u22-relational-model-and-core-sql) · [U23 Analytical SQL](#u23-analytical-sql) · [U24 Storage engines ★](#u24-storage-engines-and-indexing) · [U25 Query plans and vector search ★](#u25-query-execution-explain-analyze-and-vector-search) |
| [Stage 5: Job-ready backend engineer](#stage-5-job-ready-backend-engineer-u26-u34) | [U26 Spring Boot](#u26-spring-boot-apis-and-clean-architecture) · [U27 Spring and Hibernate internals ★](#u27-spring-and-hibernate-under-the-hood) · [U28 Storage and Docker](#u28-storage-cdns-and-docker) · [U29 Web security](#u29-web-security) · [U30 Caching and messaging](#u30-scale-basics-caching-messaging-and-redis) · [U31 Design patterns](#u31-design-patterns) · [U32 Testing strategy](#u32-testing-strategy) · [U33 Capstone ★](#u33-ai-assisted-development-and-the-capstone) · [U34 Interviews ★](#u34-interview-readiness) |
| **[Phase 2](#phase-2-senior-engineer-u35-u43): Senior engineer.** Goal: own production systems end to end | [U35 JVM and garbage collection ★](#u35-jvm-architecture-and-garbage-collection) · [U36 Modern concurrency ★](#u36-the-java-memory-model-and-modern-concurrency) · [U37 Performance ★](#u37-diagnostics-performance-method-and-the-kernel-network-stack) · [U38 Production databases ★](#u38-transactions-and-production-databases) · [U39A Distributed data ★](#u39a-distributed-data-and-consensus) · [U39B Data in motion ★](#u39b-data-in-motion-events-transactions-and-pipelines) · [U40 Resilience ★](#u40-resilience-and-observability) · [U41 Cloud and Kubernetes ★](#u41-cloud-kubernetes-and-infrastructure-as-code) · [U42 Code review](#u42-code-review-refactoring-and-open-source) · [U43 Architecture ★](#u43-architecture-and-api-evolution) |
| **[Phase 3](#phase-3-staff-engineer-u44-u46): Staff engineer.** Goal: lead technical direction across teams | [U44 System design ★](#u44-system-design-at-staff-level) · [U45 Incident labs ★](#u45-cross-domain-incident-labs) · [U46 Staff skills](#u46-staff-skills-writing-influence-and-multiplying-others) |
| **[Phase 4](#phase-4-principal-engineer-u47): Principal engineer.** Goal: set technical strategy for the whole organization | [U47 Technical strategy](#u47-principal-technical-strategy) |

You earn Staff and Principal titles through scope and impact at work. This roadmap builds the skills. Promotion comes from using them on real problems and making that impact visible.

---

## How to use this roadmap

A phase or unit is finished when you can do what it describes, not after a set amount of time.

### Getting started

1. Score yourself in the [self-assessment](#self-assessment-find-your-gaps), from 0 to 3 per area.
2. Start at the earliest unit where a core area scores 0 or 1. Skim or skip units where you already score 3.
3. Set up the toolchain: the latest Java LTS JDK, IntelliJ IDEA, Gradle or Maven, Git and Docker.
4. Set a steady daily rhythm that balances building, studying and writing up what you learned.
5. Start two documents. Both help later, when you go for a senior or staff promotion:
   - A **learning log** in your own words. After each session, write the main idea, one example and one open question. Writing your own notes beats letting AI summarize for you.
   - A **"brag doc"**: a list of the work you have shipped.
6. Repeat the self-assessment after each stage, and plan again from the lowest scores.

### How to read a unit

Open **Lesson plan** in a unit to see its lessons, in order. The rows named C1, C2 and so on are **build checkpoints**: you stop reading and build something for about an hour. A lesson that was added later takes the next free number, so a table can show Lesson 10 right after Lesson 5. Follow the rows from top to bottom.

The lesson plans use four short labels:

| Label | What to do |
| --- | --- |
| **Prove it** | Explain this point from memory, in your own words, before you move on |
| **Compare** | Look at two or three solutions, predict the trade-offs of each, then say which one you'd choose and why |
| **Bug hunt** | Find the bug in a broken example before you read the explanation |
| **Try first** | Attempt the problem before you read the lesson. These rows combine ideas you already know |

Everything without a **Try first** label is meant to be taught first and practiced second.

Four more conventions:

- **On Synapse** lists lessons from other books on this site: Java, SQL, Low Level Design, System Design and DSA Helmsman. They give you a second explanation of the same topics. DSA Helmsman is a private book: you must sign in to read it, and its owner must have given you access.
- **Tests.** In U01 to U05, start from tests that someone else wrote from the project's spec. An AI agent can do this for you. From U06 on, you write your own tests.
- **You don't need C before U16.** Skip any comparison with C until then. U16 to U21 use a little C, and the [C refresher](#c-refresher-before-u16) teaches it from scratch.
- **Projects come back.** You extend the log analyzer, the key-value store, the API and the capstone over many units, so keep each one in its own Git repository.

### Daily practice alongside the units

| When | What to practice |
| --- | --- |
| U01 to U06 | 2 or 3 short Java drills per lesson, about 20 minutes in all: one on the new topic, one on a mistake you made before, and one where you find the test input that exposes a bug. An AI agent can write them for you |
| U07 to U10 | 2 problems a day in the unit's own patterns. Don't time yourself until a pattern makes sense |
| U11 and U12 | 2 problems a day, mixing the patterns of U07 to U10 |
| U13 and U14 | 2 problems a day in the unit's own patterns |
| After U14 | A mix of all patterns, plus dynamic programming, which U34 teaches in full |
| After U10 | One mock coding interview a week |
| After U31 | Alternate mock coding interviews with mock low-level design interviews |
| After U33 | Add a mock system design interview every other week. From U39B on, aim for Senior or Staff level |

### Using AI while you learn

AI can make you a faster engineer or a weaker one. It depends on how you use it while you learn. The rules below follow [How Should I Use AI as a College Student?](https://tobiasduerschmid.github.io/blog/how-should-i-use-ai-as-a-college-student/) by Tobias Dürschmid (2026), which summarizes the research. Its core rule: use AI to support the practice your goal requires, never to replace it.

- **The skill a unit trains is yours.** In every project, you write the code that exercises the unit's topics. AI may handle work that isn't the point, such as build files, boilerplate, or a Dockerfile in a unit that isn't about Docker.
- **Attempt first, then ask.** Before you ask for help, predict, sketch a plan, or name exactly what you don't understand. If you're missing a prerequisite, get an explanation or a worked example first, then practice on your own.
- **Know what you're building, then plan before you code.** Start each project from a clear spec with concrete examples and edge cases. Then write a plan in a few numbered steps, and mark the step you can't justify yet. Ask about that step, not for the code.
- **Read, note, then ask.** After you read a primary source, write your own notes first. Then ask AI about one possible gap, and check its answer against the passage. A summary written for you replaces the reading instead of supporting it.
- **Debug it yourself first.** Developers who learned a new library with AI help scored lowest on debugging. Spend real time on a failing test before you ask. Then ask for a hint about your hypothesis, not for a fix.
- **Get help at once with tooling problems.** The debugging rule applies to the skill you're building. Build-file syntax, IDE settings or a broken Docker setup are not that skill, unless the unit is about them. Get help and move on.
- **Understand every generated line.** If AI writes code for you, predict what it does, explain each key decision, and test the edge cases. Then write a related variant without it.
- **Predict before you compare.** Ask for alternative solutions only after you've predicted their trade-offs: correctness, time, space and readability.
- **Review yourself before AI reviews you.** Rate your own work on correctness, edge cases, readability and tests. Then ask for feedback on your ratings.
- **Prove it without AI.** About a week after you finish a project, rebuild its core piece from scratch, with no AI and no notes. If you can't, you haven't learned it yet.

Before you keep any AI output, check five things:

1. **Accuracy:** did you verify it?
2. **Alignment:** does it serve the skill you're building?
3. **Effort:** did you retrieve, explain or debug anything yourself?
4. **Transfer:** could you do a similar task without AI?
5. **Ownership:** can you explain every line?

### Builder sprints

When a stage ends, spend half a day to a day building something only because you're curious. Pick one feature or experiment on a project you keep extending, such as the key-value store, the log analyzer, your Spring Boot API or the capstone. A sprint has no "done when", no scoring and no deadline. An experiment that fails still counts.

Good moments for a sprint are after U06, U14, U21, U25, U34 and U43.

---

## Self-assessment: find your gaps

Score each area honestly:

- **0:** never used it
- **1:** followed a tutorial
- **2:** used it in a real project
- **3:** could teach it, and debug it in production

Your lowest scores are your syllabus. The last column takes you to the units that teach each area.

| Area | Level | Your score (0-3) | What a 3 looks like | Where to learn it |
| --- | --- | --- | --- | --- |
| Java language (OOP, generics, records, streams) | Core |  | Writes idiomatic modern Java; explains Effective Java items | [U01](#u01-java-from-zero), [U04](#u04-oop-modern-java-and-solid), [U06](#u06-functional-java-build-tools-and-testing) |
| Data structures and algorithms | Core |  | Picks the right collection and explains its Big-O and internals | [U07 to U14](#stage-2-algorithms-collections-and-an-ai-agent-u07-u14) |
| Linux, Git, command line | Core |  | Comfortable debugging on a server over SSH | [U02](#u02-linux-git-and-how-programs-run) |
| Operating systems | Core |  | Explains processes, virtual memory, scheduling and `fsync` from the kernel's side | [U02](#u02-linux-git-and-how-programs-run), [U16](#u16-cpu-scheduling-and-concurrency-in-the-os), [U17](#u17-virtual-memory-allocators-and-containers), [U18](#u18-file-systems-and-async-io) |
| Computer networking | Core |  | Traces a request from DNS to TCP to TLS to HTTP, and debugs it with `tcpdump` | [U19](#u19-network-foundations-and-tcp), [U20](#u20-congestion-control-nat-dns-and-http-clients), [U21](#u21-http2-http3-tls-and-grpc-plus-the-pokedex-build) |
| SQL and data modeling | Core |  | Designs schemas, reads query plans, picks indexes | [U22 to U25](#stage-4-databases-u22-u25) |
| HTTP, REST and API design | Core |  | Designs versioned, well-documented APIs | [U20](#u20-congestion-control-nat-dns-and-http-clients), [U26](#u26-spring-boot-apis-and-clean-architecture) |
| Spring Boot ecosystem | Core |  | Builds secured, tested services without a tutorial | [U26](#u26-spring-boot-apis-and-clean-architecture), [U29](#u29-web-security) |
| Spring and Hibernate internals | Senior |  | Explains proxies, transactions and the persistence context, and fixes N+1 and lost updates | [U27](#u27-spring-and-hibernate-under-the-hood) |
| Testing (JUnit, Mockito, Testcontainers) | Core |  | Writes fast, reliable unit and integration suites | [U06](#u06-functional-java-build-tools-and-testing), [U26](#u26-spring-boot-apis-and-clean-architecture) |
| Testing strategy | Senior |  | Chooses what to test at each level; uses contract, property-based and mutation testing | [U32](#u32-testing-strategy) |
| Security engineering (OAuth 2.0, threat modeling) | Senior |  | Secures service-to-service calls and leads a threat-modeling session | [U29](#u29-web-security) |
| Docker, CI/CD, cloud basics | Core |  | Ships a service from commit to production automatically | [U28](#u28-storage-cdns-and-docker), [U33](#u33-ai-assisted-development-and-the-capstone) |
| Cloud, Kubernetes, infrastructure as code | Senior |  | Runs JVM services on Kubernetes with zero-downtime deploys; writes Terraform | [U41](#u41-cloud-kubernetes-and-infrastructure-as-code) |
| Concurrency and the JVM (threads, GC, profiling) | Senior |  | Diagnoses memory leaks and latency with JFR or a profiler | [U35](#u35-jvm-architecture-and-garbage-collection), [U36](#u36-the-java-memory-model-and-modern-concurrency), [U37](#u37-diagnostics-performance-method-and-the-kernel-network-stack) |
| Performance and capacity | Senior |  | Sizes pools with Little's Law and finds bottlenecks with the USE method | [U37](#u37-diagnostics-performance-method-and-the-kernel-network-stack) |
| Code review and legacy code | Senior |  | Gives reviews that teach; refactors untested code safely | [U42](#u42-code-review-refactoring-and-open-source) |
| Architecture and API evolution | Senior |  | Draws service boundaries and changes APIs without breaking clients | [U43](#u43-architecture-and-api-evolution) |
| Messaging and caching (Kafka, RabbitMQ, Redis) | Senior |  | Handles ordering, retries and idempotency correctly | [U30](#u30-scale-basics-caching-messaging-and-redis) |
| Distributed systems fundamentals | Senior |  | Explains consistency, replication and partitioning trade-offs | [U39A](#u39a-distributed-data-and-consensus) and [U39B](#u39b-data-in-motion-events-transactions-and-pipelines) |
| Observability and operations | Senior |  | Sets SLOs, builds dashboards, leads incident reviews | [U40](#u40-resilience-and-observability), [U45](#u45-cross-domain-incident-labs) |
| System design at scale | Staff |  | Leads design reviews across several teams | [U44](#u44-system-design-at-staff-level) |
| Technical writing (design docs, RFCs, ADRs) | Staff |  | Docs regularly drive decisions across teams | [U46](#u46-staff-skills-writing-influence-and-multiplying-others) |
| Mentoring and influence | Staff |  | Others grow faster because of you | [U46](#u46-staff-skills-writing-influence-and-multiplying-others) |
| Business and product sense | Staff / Principal |  | Ties technical bets to revenue, cost or risk | [U46](#u46-staff-skills-writing-influence-and-multiplying-others) |
| Technical strategy | Principal |  | Writes multi-year direction that leadership adopts | [U47](#u47-principal-technical-strategy) |

[↑ Back to the path at a glance](#the-path-at-a-glance)

---

## Course map: boot.dev to Java

Every course in boot.dev's backend path ([official course list](https://cdn.jsdelivr.net/gh/bootdotdev/curriculum@main/paths/backend.md)) appears here, in boot.dev's order. The units take some of them in a different order, so use the last column to find each one.

- Courses marked *Keep* are language-neutral. Take them on boot.dev as they are.
- For the rest, you can still read boot.dev's lessons for the concepts, but write every exercise and project in Java.
- Two projects are swapped for backend ones: Bookbot becomes a log analyzer, and Asteroids becomes a key-value store. They train the same skills on data and designs you will meet again.

| # | boot.dev course | Java replacement | Key Java topics and tools | Unit |
| --- | --- | --- | --- | --- |
| 1 | Learn Coding Basics | Java fundamentals | Types, control flow, methods, arrays, JShell | [U01](#u01-java-from-zero) |
| 2 | Learn Linux | *Keep* | Bash, file system, permissions, processes | [U02](#u02-linux-git-and-how-programs-run) |
| 3 | Build a Bookbot | Log analyzer CLI in Java (replaces Bookbot) | `java.nio.file.Files`, `Map`, sorting, percentiles, `main` and args | [U03](#u03-log-analyzer-build) |
| 4 | Learn Git | *Keep* | Branching, rebasing, pull requests | [U02](#u02-linux-git-and-how-programs-run) |
| 5 | Learn Object Oriented Programming | Java OOP | Classes, interfaces, composition, records, enums, sealed types, generics | [U04](#u04-oop-modern-java-and-solid) |
| 6 | Build an Asteroids Game | Key-value store in Java (replaces the game) | REPL, sealed command types, expiry, safe removal while iterating | [U05](#u05-key-value-store-build) |
| 7 | Learn Functional Programming | Functional Java | Lambdas, Streams, `Optional`, immutability, pattern matching | [U06](#u06-functional-java-build-tools-and-testing) |
| 8 | Build an AI Agent | AI agent in Java | LangChain4j or Spring AI, LLM API calls, tool calling | [U12](#u12-ai-agent-build) |
| 9 | Learn Data Structures and Algorithms | DS&A in Java | Collections internals, trees, graphs, BFS/DFS, Big-O | [U07 to U14](#stage-2-algorithms-collections-and-an-ai-agent-u07-u14) |
| 10 | Build a Static Site Generator | Markdown-to-HTML generator | Recursion, file I/O, commonmark-java, JUnit tests | [U15](#u15-site-generator-and-personal-project) |
| 11 | Personal Project 1 | Your choice, in Java | Gradle or Maven project, README, tests | [U15](#u15-site-generator-and-personal-project) |
| 12 | Learn Golang | Intermediate Java and build tools | Gradle/Maven, exceptions, JUnit, Mockito, concurrency, virtual threads | [U06](#u06-functional-java-build-tools-and-testing), [U16](#u16-cpu-scheduling-and-concurrency-in-the-os) |
| 13 | Learn HTTP Clients | HTTP clients in Java | `java.net.http.HttpClient`, Jackson JSON, `CompletableFuture` | [U20](#u20-congestion-control-nat-dns-and-http-clients) |
| 14 | Build a Pokedex | Pokedex CLI in Java | PokeAPI, REPL loop, cache with expiry, `ConcurrentHashMap` | [U21](#u21-http2-http3-tls-and-grpc-plus-the-pokedex-build) |
| 15 | Learn SQL | *Keep*, then add JDBC | PostgreSQL, joins, indexes, plain JDBC | [U22](#u22-relational-model-and-core-sql), [U23](#u23-analytical-sql) |
| 16 | Build a Blog Aggregator | RSS aggregator in Java | PostgreSQL, Flyway, Spring JDBC or jOOQ, scheduled fetching | [U24](#u24-storage-engines-and-indexing), [U25](#u25-query-execution-explain-analyze-and-vector-search) |
| 17 | Learn HTTP Servers | REST APIs with Spring Boot | Controllers, validation, Spring Data JPA, JWT auth, error handling | [U26](#u26-spring-boot-apis-and-clean-architecture) |
| 18 | Learn File Storage and CDNs | S3 and CloudFront with Java | AWS SDK for Java v2, presigned URLs, multipart uploads | [U28](#u28-storage-cdns-and-docker) |
| 19 | Learn Docker | *Keep*, plus Java specifics | Multi-stage Dockerfiles or Jib, JVM memory in containers | [U28](#u28-storage-cdns-and-docker) |
| 20 | Learn Web Security | Spring Security | OWASP Top 10, BCrypt/Argon2, JWT, CORS, CSRF | [U29](#u29-web-security) |
| 21 | Learn Pub/Sub Architecture | Messaging in Java | RabbitMQ with Spring AMQP, then Kafka with Spring for Apache Kafka | [U30](#u30-scale-basics-caching-messaging-and-redis) |
| 22 | Learn Redis | *Keep*, plus Java client | Spring Data Redis or Lettuce, caching patterns | [U30](#u30-scale-basics-caching-messaging-and-redis) |
| 23 | Learn AI Coding | AI-assisted Java development | Coding agents in IntelliJ or the terminal; reviewing AI output | [U33](#u33-ai-assisted-development-and-the-capstone) |
| 24 | Capstone Project | Spring Boot capstone | Several services, PostgreSQL, Kafka, Redis, Docker Compose, Testcontainers, CI | [U33](#u33-ai-assisted-development-and-the-capstone) |
| 25 | Learn to Find a Job | *Keep*, plus Java interview prep | DS&A in Java, Spring and JVM interview questions | [U34](#u34-interview-readiness) |

boot.dev's path has no full course on operating systems or computer networking, so U16 to U21 fill that gap. U27 (Spring and Hibernate internals), U31 (design patterns) and U32 (testing strategy) are additions too.

[↑ Back to the path at a glance](#the-path-at-a-glance)

---

## Phase 1: Java backend foundations

Phase 1 has five stages and 34 units. In each unit, use the resource marked **Primary** first.

**Phase 1 is done when** you can build, test, containerize and deploy a secured Spring Boot service with a database, cache and message queue, without following a tutorial.

---

## Stage 1: Java foundations (U01-U06)

This stage turns you from someone who writes Java into someone who designs with it. Before you start, install [Eclipse Temurin JDK 25](https://adoptium.net/temurin/releases) (the current LTS release) and [IntelliJ IDEA](https://www.jetbrains.com/idea/download/). Since version 2025.3 there is [one IntelliJ IDEA](https://blog.jetbrains.com/idea/2025/12/intellij-idea-unified-release/) instead of separate Community and Ultimate downloads, and its free features are enough here.

### U01 Java from zero

You learn the language from the ground up: types, control flow, methods, arrays, strings and input. You also learn what the JVM does with your code, and where your data lives in memory.

<details>
<summary><strong>Lesson plan:</strong> 12 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | [How Java runs](/synapse/from-bytes-to-backends/java-from-zero/u01-l01-how-java-runs) | JDK, JRE and JVM; javac → bytecode → JVM vs gcc; interpreter and JIT; `java File.java`; compact source files and instance `main`; JShell |
| 2 | [Your tools](/synapse/from-bytes-to-backends/java-from-zero/u01-l02-debugger-and-stack-traces) | IntelliJ run configurations, breakpoints, stepping, reading a stack trace |
| 3 | [Primitives and arithmetic](/synapse/from-bytes-to-backends/java-from-zero/u01-l03-primitives-and-arithmetic) | 8 primitive types, literals, `var`, operators, integer division, casting, silent overflow vs C's undefined behavior, `Math.addExact`, floating point and money (`BigDecimal`, `long` cents) |
| 4 | [Control flow](/synapse/from-bytes-to-backends/java-from-zero/u01-l04-control-flow) | `if`, `switch` statements vs expressions, `for`, `while`, `do-while`, enhanced `for`, `break` and `continue` |
| C1 | **Build checkpoint** (60 min) | Pick a 100-line CLI program and write (or ask for) a complete spec for it. Then build a first working version of one feature in `main`, using only Lessons 1-4, until it passes tests written from the spec |
| 5 | [Methods and classes](/synapse/from-bytes-to-backends/java-from-zero/u01-l05-methods-and-classes) | Parameters, return values, overloading, scope, `static` vs instance, classes vs C structs |
| 6 | [Stack, heap and references](/synapse/from-bytes-to-backends/java-from-zero/u01-l06-stack-heap-and-references) | What lives where, references vs pointers, `null` and `NullPointerException`, GC vs `malloc`/`free`, how Java still leaks |
| 7 | [Java is always pass-by-value](/synapse/from-bytes-to-backends/java-from-zero/u01-l07-pass-by-value) | The swap puzzle; mutating through a reference vs reassigning it (**prove it**). **Bug hunt** |
| 8 | [`static`, `final`, access modifiers, immutability](/synapse/from-bytes-to-backends/java-from-zero/u01-l08-static-final-immutability) | `final` on primitives vs references, immutable classes, defensive copies |
| C2 | **Build checkpoint** (60 min) | Restructure the CLI into methods and a small class with private, `final` fields where they fit, driven from `main` with fixed inputs (0, 1 and many) |
| 9 | [Strings I: identity vs equality](/synapse/from-bytes-to-backends/java-from-zero/u01-l09-strings-identity-vs-equality) | String immutability, `==` vs `.equals()`, the string pool, `new String("abc")`, wrappers, autoboxing, the `Integer` cache |
| 10 | Strings II: building text | Compact strings, `+=` in a loop vs `StringBuilder`, text blocks, formatting. **Compare** |
| 11 | Arrays and `ArrayList` | Arrays in memory (fixed length, bounds-checked, `length` stored with the array), `Arrays` utilities, `ArrayList`, iterating, searching, sorting, `remove(int)` vs `remove(Object)`. **Bug hunt** |
| 12 | Input, output and the CLI design | `Scanner`, `printf`, command-line arguments, and the input and output design for C3 |
| C3 | **Build checkpoint** (60 min) | Finish the CLI: input from `Scanner` and command-line arguments, a list of records, `printf` output, about 100 lines in all |

</div>

</details>

**Optional extra courses.** This book's lessons are the main course for U01, U04 and U06. If a lesson isn't in the book yet, or you want more practice or a second explanation, pick one of these:

| Option | Cost | How current | Best for |
| --- | --- | --- | --- |
| [University of Helsinki Java Programming MOOC](https://java-programming.mooc.fi/), Parts 1-7 | Free | Legacy course, no longer updated; predates records, sealed types and virtual threads | The deepest free set of auto-tested exercises |
| [Hyperskill Java Developer track](https://hyperskill.org/courses/17-java-developer) (JetBrains Academy) | Free to start; full access and certificates are paid | Current platform that runs inside IntelliJ; the course page doesn't state a Java version | A structured, interactive course on current tooling |
| [Dev.java](https://dev.java/learn/) plus the [Exercism Java track](https://exercism.org/tracks/java) | Free | Official Oracle tutorials, kept current | Self-directed learners who want free and current |

For the newest language features (records, `var`, switch expressions, sealed types), Dev.java is the reference to trust.

**Also useful**

- [Dev.java: Your First Steps in Java](https://dev.java/learn/first-steps/) and [Language Basics](https://dev.java/learn/language/constructs/): Oracle's official, current tutorials.
- [Exercism Java track](https://exercism.org/tracks/java): 159 free exercises with optional human mentor feedback.
- [`BigDecimal` (Java 25 API)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/math/BigDecimal.html): the class to use for money, unless you store whole cents in a `long`. Never use `double` for money.

**On Synapse**

- [First Steps: Overview](/synapse/programming-languages/java/first-steps/index) (Java)
- [Control Flow: Overview](/synapse/programming-languages/java/control-flow/index) (Java)
- [Classes & Objects: Overview](/synapse/programming-languages/java/classes-and-objects/index) (Java)
- [The Collections Framework](/synapse/programming-languages/java/core-libraries/the-collections-framework) (Java)
- [Input & Output](/synapse/programming-languages/java/first-steps/input-and-output) (Java)

**Practice:** the exercises in each lesson, a few short drills, and the build checkpoints. Exercism and the MOOC are optional extra practice.

**Done when:** you can write a 100-line program with methods, loops and lists without a tutorial.

### U02 Linux, Git and how programs run

You learn the command line and Git, the two tools you use every day. Then you look underneath, at how the operating system starts and runs a program.

<details>
<summary><strong>Lesson plan:</strong> 14 lessons and 4 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | The shell and the file system | Terminals vs shells (Bash, Zsh), prompts, history, tab completion; absolute and relative paths, `~`, `.` and `..`; `ls`, `cd`, `cp`, `mv`, `rm`, `mkdir`, `find`; hidden files; `man` and `--help` |
| 2 | Programs and the environment | How the shell finds a program (`PATH`, `which`, `type`), the execute bit, environment variables and `export`, shebangs and running scripts; package managers (`apt`, Homebrew) and SDKMAN for JDK versions |
| 3 | Input, output and pipes | Stdin, stdout and stderr as file descriptors 0, 1 and 2 (the numbers the `read` and `write` system calls use), redirection (`>`, `>>`, `2>`, `2>&1`, `<`), pipes, text tools: `grep`, `sort`, `uniq`, `wc`, `cut`, `tr`, `strings`, `less`, `head`, `tail -f` |
| 4 | Permissions, users and SSH | Users and groups, `rwx` bits and octal modes, `chmod`, `chown`, root and `sudo`, reading a permission error; `nano` and `vim` survival; `ssh`, `scp`, SSH key pairs and `authorized_keys` |
| C1 | **Build checkpoint** (60 min) | OverTheWire Bandit levels 0-10, with a log of the commands you used for each level in your notes (never the passwords) |
| 5 | Processes, signals and jobs | `ps`, `top`, process IDs and parents, `kill` and signals (`SIGTERM`, `SIGKILL`, `SIGINT` from Ctrl-C, `SIGHUP`), background jobs (`&`, `jobs`, `fg`, `bg`, `nohup`), exit codes and `$?`, `&&` and `\|\|` |
| 6 | Shell scripting | Variables and quoting (the space-in-a-file-name trap), `[[ ]]` tests and `if`, `for` and `while` loops, functions, arguments (`$1`, `$@`), exit codes, `set -euo pipefail`; designing the backup script. **Bug hunt** |
| 7 | Git basics and internals | `init`, `add`, `commit`, `status`, `log`, `.gitignore`; the object model: blobs, trees, commits, refs and `HEAD`, explored with `git cat-file` |
| C2 | **Build checkpoint** (60 min) | Bandit levels 11-15, then the Bash backup script (a dated archive of a folder, keeps the last N, safe with spaces in names, non-zero exit on failure) in its own Git repository with small commits, passing shell tests written from the spec |
| 8 | Branching and merging | `branch`, `switch`, fast-forward vs merge commits, three-way merges, reading and resolving a merge conflict |
| 9 | Rewriting history safely | `rebase` and interactive rebase, `reset --soft`, `--mixed` and `--hard`, `revert`, `reflog` to recover a lost commit; never rewriting shared history. **Compare**: merge vs rebase |
| 10 | Remotes and pull requests | `clone`, `fetch`, `pull`, `push`, tracking branches, GitHub pull requests and code review, resolving a conflict in a pull request |
| C3 | **Build checkpoint** (45 min) | Git drill: rebase a feature branch onto a moved `main`, resolve the conflict, recover a "lost" commit with `reflog`; push the backup-script repository to GitHub and review your own pull request; checked with `git log --graph` and other commands |
| 11 | User mode, kernel mode and system calls | Why programs can't touch the hardware, privilege rings, the system-call trap (`syscall` → trap table → kernel stack → return to user mode), the system library's wrappers, output buffering (many `print` calls, one `write`, seen in `strace`); a first look at `strace` |
| 12 | Anatomy of a process | The process control block, the address-space layout (text, data and BSS, a heap growing up, a stack growing down) mapped onto `/proc/<pid>/maps` of a running Java process, plus `status` and `fd` |
| 13 | `fork`, `exec` and `wait` | `fork` returning twice, `execve` replacing the program, `wait` and exit status, zombies and orphans, the two-`fork` puzzle as annotated pseudocode (count the processes and outputs; no C needed); Java's `ProcessBuilder` |
| 14 | Processes vs threads | What threads share (heap, code, file descriptors) and what each owns (stack, registers, program counter), Java's `Thread` at a glance, multi-process vs multi-thread by fault isolation and memory; the whole `ls` walk-through: shell, `fork`, `exec`, system calls, exit (**prove it**) |
| C4 | **Build checkpoint** (60 min) | `strace` needs Linux (on macOS or Windows, set up a Linux VM or container first; U17 and U18 use it again): explain five of the system calls `strace ls` shows, then the main groups of system calls in `strace -f -c java Hello` |

</div>

</details>

**Resources for Linux**

- **Primary:** [boot.dev Learn Linux](https://www.boot.dev/courses/learn-linux): about 10 hours across 66 lessons.
- [The Linux Command Line by William Shotts](https://linuxcommand.org/tlcl.php): the best free book on the subject, available as a PDF.
- [MIT Missing Semester (2026)](https://missing.csail.mit.edu/): lectures with videos on the shell, the command-line environment, debugging, Git and packaging.
- [OverTheWire Bandit](https://overthewire.org/wargames/bandit/): a game played over SSH that drills the commands.

**Resources for Git**

- **Primary:** [boot.dev Learn Git](https://www.boot.dev/courses/learn-git): about 8 hours, taught by ThePrimeagen, and covers internals first.
- [Pro Git book](https://git-scm.com/book/en/v2): free and official; read chapters 1-3 and 7.
- [Learn Git Branching](https://learngitbranching.js.org/): interactive visual exercises for branching and rebasing.

For Lessons 11 to 14, use the [operating systems resources](#operating-systems-resources).

**Practice:** complete Bandit levels 0-15, and write one Bash script that backs up a folder.

**Done when:**

- you can SSH into a Linux server, find a log file, filter it with `grep` and pipes, and fix a permissions error
- you can rebase a feature branch, resolve a conflict, and recover a lost commit with `reflog`

### U03 Log analyzer build

This project replaces boot.dev's Bookbot, which counts the letters in a book. The Java skills are the same, applied to the kind of file a backend engineer reads every week.

<details>
<summary><strong>Lesson plan:</strong> 5 lessons and 2 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Files and paths | `Path` and `Files`, reading line by line (`Files.newBufferedReader`, `Files.lines`) vs `readAllLines`, UTF-8, relative paths and the working directory; `IOException` as a checked exception: `try`/`catch`, `throws` and try-with-resources (the full story in U04); `main(String[] args)`, a usage message and exit codes |
| 2 | Parsing log lines | NGINX's `combined` format with `$request_time` added, why splitting on spaces breaks inside the quoted request line, `String.split` with a limit and `indexOf`, `Integer.parseInt` and `NumberFormatException`, counting malformed lines instead of crashing, a small immutable class per parsed line |
| 3 | Counting with maps | The `Map` interface (`put`, `get`, `getOrDefault`, `merge`, `entrySet`), boxing in `Map<String, Integer>` and the `Integer` `==` trap, `HashMap` vs `TreeMap` vs `LinkedHashMap` from the user's side: order and Big-O at a glance (internals in U08 and U11); which map you'd pick and why (**prove it**, with Lesson 4's sorting cost). **Compare** |
| C1 | **Build checkpoint** (60 min) | Start from a scaffolded Gradle project and a sample-log generator (with a few broken lines); an AI agent can write both. You write the analyzer's first half: read the log named in the argument, parse it, and print the total, a count per status code and the number of malformed lines, passing tests written from the spec |
| 4 | Sorting and the top 10 | `Comparable` vs `Comparator`, `Map.Entry.comparingByValue().reversed()`, `thenComparing` for deterministic ties, `List.sort` and taking the first 10; a lambda as a function you pass (the full story in U06); the cost of sorting, O(N log N) |
| 5 | Percentiles | Why the average hides slow users and what p99 means (**prove it**), the nearest-rank method ⌈p/100 × N⌉, 1-based rank vs 0-based index, edge cases (N = 1, p = 100, no valid lines), integer arithmetic for the rank, one sort for all three percentiles. **Bug hunt** |
| C2 | **Build checkpoint** (60 min) | Finish the analyzer: the 10 most requested paths with ties broken by path, p50, p95 and p99 response times, and the complete report, passing tests written from the spec |

</div>

</details>

**Resources**

- [Dev.java: file I/O](https://dev.java/learn/api/io/)
- [Dev.java: Collections and Streams](https://dev.java/learn/api/collections-and-streams/)
- [NGINX log module](https://nginx.org/en/docs/http/ngx_http_log_module.html): defines the `combined` log format and the `$request_time` variable that your sample log uses.

**On Synapse**

- [I/O, Files & NIO.2](/synapse/programming-languages/java/advanced/io-files-and-nio2) (Java)
- [Sets & Maps](/synapse/programming-languages/java/core-libraries/sets-and-maps) (Java)

**Build:** a program that takes an access log's path as an argument and prints:

- the total number of requests
- a count for each status code
- the 10 most requested paths
- p50, p95 and p99 response times (for example, 95% of requests finish within the p95 time)
- how many lines it skipped as malformed

Use NGINX's `combined` format, with `$request_time` (seconds, millisecond resolution) added to the end of each line. You can let an AI agent write a small generator that produces a sample log with a few deliberately broken lines. The analyzer itself is yours.

**Where it goes next:** [U06](#u06-functional-java-build-tools-and-testing) rewrites its counting with streams and adds tests. [U16](#u16-cpu-scheduling-and-concurrency-in-the-os) runs it over 1,000 log files with virtual threads.

### U04 OOP, modern Java and SOLID

You learn to design with objects: classes, interfaces, records, sealed types, generics and exceptions. You end with the SOLID principles, five guidelines for code that is easy to change.

<details>
<summary><strong>Lesson plan:</strong> 12 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Classes, encapsulation and packages | Encapsulation as protecting invariants (not a getter and a setter for every field), constructors that validate, `this`, access modifiers revisited, packages, imports and package-private visibility |
| 2 | Inheritance and polymorphism | `extends`, `super`, overriding and `@Override`, dynamic dispatch (a per-class method table, the vtable), abstract classes, `protected`, `final` classes and methods, what every class inherits from `Object` |
| 3 | Interfaces and composition | Interfaces as contracts, default and static methods, implementing several interfaces, the fragile base class problem, composition with delegation; choosing an interface, an abstract class or a record. **Compare** |
| 4 | `equals`, `hashCode` and `toString` | The `equals` contract (reflexive, symmetric, transitive, consistent, `null`), why `hashCode` must agree, shown with a `HashSet` (**prove it**), a key mutated inside a `HashMap` and lost, `Objects.equals` and `Objects.hash`, `getClass` vs `instanceof`, a useful `toString`. **Bug hunt** |
| C1 | **Build checkpoint** (60 min) | Library system v1: members, items and loans as classes with validating constructors and private `final` fields, an interface for anything that can be borrowed, and value equality on an ISBN, passing tests written from the spec |
| 5 | Records and enums | Records (canonical and compact constructors, validation, defensive copies of list fields, the generated `equals`, `hashCode` and `toString`, when not to use one), enums with fields, constructors and methods, `EnumMap` and `EnumSet` |
| 6 | Sealed types and pattern matching | Sealed interfaces and classes, `permits`, sum and product types, an exhaustive `switch` with type patterns, record patterns, guards with `when`, why leaving out `default` is safer |
| 7 | Generics I | Generic classes and methods, type parameters, bounded types (`<T extends Comparable<T>>`), type erasure (why `new T()` and `instanceof List<String>` don't compile), raw types and unchecked warnings |
| 8 | Generics II | Invariance (`List<Object>` vs `List<String>`), covariant arrays and `ArrayStoreException`, wildcards `? extends` and `? super`, PECS with `Collections.copy`, compiler-error puzzles |
| C2 | **Build checkpoint** (60 min) | Library system v2: a sealed `Item` with records for books, DVDs and magazines, a loan-status enum with fields, a generic catalog with a bounded method, and late fees from an exhaustive pattern-matching `switch`, passing tests written from the spec |
| 9 | Exceptions | Checked vs unchecked, `Error` vs `Exception`, the hierarchy, custom exceptions with a cause, try-with-resources and `AutoCloseable` (suppressed exceptions), `finally` traps, failing fast and never swallowing |
| 10 | SOLID I: single responsibility and open-closed | God classes and reasons to change, a rigid `if`/`else` chain that forces edits to tested code, opening it for extension with polymorphism; the smelly code comes first, with what breaks under a new requirement |
| 11 | SOLID II: Liskov, interface segregation, dependency inversion | Behavioral subtyping (square extends rectangle, the read-only list trap), splitting fat interfaces, depending on abstractions so business rules never depend on a database or payment library |
| 12 | Five patterns, first look | The pain each removes, with one small example each: Strategy, Factory, Builder, Observer and Decorator (the full treatment in U31); check: a code review with 3 hidden SOLID violations (**try first**) |
| C3 | **Build checkpoint** (60 min) | Library system v3: custom exceptions for the loan rules, then a refactor of one class to fix a SOLID violation, with every test still green, passing tests written from the spec |

</div>

</details>

**Resources**

- **Primary:** this book's lessons, as they are published. Until then, use the Dev.java pages below. For extra practice, Parts 4-6 and 8-11 of the Helsinki MOOC from [U01](#u01-java-from-zero) are heavily object-oriented.
- Dev.java: [Classes and Objects](https://dev.java/learn/language/oop/classes-objects/), [Records](https://dev.java/learn/language/oop/records/), [Inheritance](https://dev.java/learn/language/oop/inheritance/), [Interfaces](https://dev.java/learn/language/oop/interfaces/), [Generics](https://dev.java/learn/language/fp/generics/).
- [Effective Java, 3rd edition (Joshua Bloch)](https://www.informit.com/store/effective-java-9780134685991): the standard book on writing good Java. Read the chapters on creating objects, classes and interfaces, and generics.
- [Refactoring Guru: Design Patterns in Java](https://refactoring.guru/design-patterns/java): clear diagrams and Java code for every classic pattern.

**On Synapse**

- [Classes & Objects: Overview](/synapse/programming-languages/java/classes-and-objects/index) (Java)
- [Robust OOP & Error Handling: Overview](/synapse/programming-languages/java/robust-oop/index) (Java)
- [equals & hashCode](/synapse/programming-languages/java/core-libraries/equals-and-hashcode) (Java)
- [Enums & Records](/synapse/programming-languages/java/core-libraries/enums-and-records) (Java)
- [Sealed Classes & Pattern Matching](/synapse/programming-languages/java/robust-oop/sealed-classes-and-pattern-matching) (Java)
- [Generics](/synapse/programming-languages/java/core-libraries/generics) (Java)
- [Exceptions](/synapse/programming-languages/java/robust-oop/exceptions) (Java)
- [SOLID Principles](/synapse/low-level-design/solid-principles/solid-principles) (Low Level Design)
- [Introduction to Design Patterns](/synapse/low-level-design/design-patterns/introduction-design-patterns) (Low Level Design)

**Build:** a library system with a sealed `Item` interface, records for value objects and an enum for loan status.

**Done when:** you can explain when to choose an interface, an abstract class or a record, and implement `equals` and `hashCode` correctly.

### U05 Key-value store build

This project replaces boot.dev's Asteroids game. A game spends most of its effort on graphics, which a backend path never uses again. A small Redis-like store trains the same object-oriented design, and later units keep extending it instead of starting a new toy each time.

<details>
<summary><strong>Lesson plan:</strong> 4 lessons and 2 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | The REPL and the command design | A read-eval-print loop over standard input, tokenizing a line, a sealed `Command` interface with one record per command, a parser that returns a command or an error reply, parsing, storage and the loop in separate classes |
| 2 | Executing commands and Redis replies | A polymorphic `execute` for each command, storage in a `Map`, Redis-style replies (`OK`, `(nil)`, `(integer) 1`, error lines), `INCR` on a missing key and on a non-integer, overflow caught with `Math.addExact`, `KEYS` with `*` as the only wildcard |
| C1 | **Build checkpoint** (60 min) | The store's REPL with `SET`, `GET`, `DEL`, `EXISTS`, `INCR` and `KEYS`, matching Redis's replies, passing tests written from the spec |
| 3 | Time and expiry | A deadline per key, `System.currentTimeMillis` vs `System.nanoTime`, `EXPIRE` and `TTL` semantics (-2 for a missing key, -1 for a key with no expiry), lazy expiry on read, why lazy expiry alone leaks keys nobody reads, a sweep every few commands, Redis's active expiry (**prove it**). **Compare**: lazy only, sweep only, both |
| 4 | Removing while iterating | Fail-fast iterators and `modCount`, why a for-each loop that removes throws `ConcurrentModificationException` even with one thread, `Iterator.remove`, `removeIf`, collecting the keys first (**prove it**). **Bug hunt** |
| C2 | **Build checkpoint** (60 min) | `EXPIRE` and `TTL`, lazy expiry on every read and a sweep every N commands that removes keys safely, passing tests written from the spec (they wait for real time; U06 fixes that with a `Clock`) |

</div>

</details>

**Resources**

- [Redis EXPIRE](https://redis.io/docs/latest/commands/expire/): the command's behavior, plus the appendix "How Redis expires keys", which explains passive and active expiry.
- [ConcurrentModificationException (Java 25 API)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ConcurrentModificationException.html): why a fail-fast iterator throws when you change the collection directly while looping over it.
- Dev.java: [Records](https://dev.java/learn/language/oop/records/) and [Interfaces](https://dev.java/learn/language/oop/interfaces/).

**Build:** a store you type commands into. It supports `SET key value`, `GET`, `DEL`, `EXISTS`, `INCR`, `EXPIRE key seconds`, `TTL` and `KEYS pattern` (with `*` as the only wildcard). Match Redis's replies where you can. For example, `TTL` returns -2 for a missing key and -1 for a key with no expiry.

**Where it goes next:** [U06](#u06-functional-java-build-tools-and-testing) redesigns its commands and makes its expiry testable. After that, it grows in five steps:

- **LRU eviction** when the store is full, using `LinkedHashMap` ([U11](#u11-java-collections-under-the-hood)). [Redis key eviction](https://redis.io/docs/latest/develop/reference/eviction/) explains why Redis only approximates LRU.
- **Thread safety** for a background expiry thread, including an atomic `INCR` ([U16](#u16-cpu-scheduling-and-concurrency-in-the-os)).
- **A crash-safe append-only log**, flushed to disk with [`FileChannel.force`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/channels/FileChannel.html) ([U18](#u18-file-systems-and-async-io)). [Redis persistence](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/) compares the fsync policies `always`, `everysec` and `no`.
- **A TCP server**, optionally speaking Redis's own protocol ([RESP specification](https://redis.io/docs/latest/develop/reference/protocol-spec/)) so that `redis-cli` can connect ([U19](#u19-network-foundations-and-tcp)).
- **Sharding** across several instances with consistent hashing ([U39A](#u39a-distributed-data-and-consensus)).

### U06 Functional Java, build tools and testing

You learn lambdas, streams and pattern matching. You also pick up the professional tooling around them: Gradle, Maven, JUnit, Mockito and logging. The tooling half replaces part of boot.dev's Learn Golang course.

<details>
<summary><strong>Lesson plan:</strong> 12 lessons and 4 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Lambdas and functional interfaces | Functional interfaces and `@FunctionalInterface`, `Function`, `Predicate`, `Supplier`, `Consumer`, `BiFunction`, `UnaryOperator`; lambda syntax, capturing effectively final variables, the four kinds of method reference, higher-order functions (`andThen`, `compose`) |
| 2 | Lambdas under the hood | An anonymous class compiles to its own `.class` file, while a lambda compiles to `invokedynamic` and `LambdaMetafactory` spins a hidden class at run time (`javap -c`); capturing vs non-capturing lambdas; `this` in a lambda vs in an anonymous class |
| 3 | Streams I: pipelines and laziness | Source, intermediate and terminal operations; `map`, `filter`, `flatMap`, `sorted`, `distinct`, `limit`, `reduce`, `collect`; laziness and short-circuiting (the execution order of a `filter` → `map` → `findFirst` pipeline: **prove it**), stateless vs stateful operations, a stream is used once. **Bug hunt** |
| 4 | Streams II: collectors and parallel streams | `groupingBy` with downstream collectors (`counting`, `mapping`), `partitioningBy`, `toMap` and its merge function, sorting map entries, primitive streams and the cost of boxing, when a plain loop is clearer, `parallelStream()` starving `ForkJoinPool.commonPool()`; stream gatherers (Java 24) for steps `map` and `filter` can't express, such as `Gatherers.windowFixed`. **Compare**: loop vs stream |
| C1 | **Build checkpoint** (60 min) | Rewrite the log analyzer's counting and top-10 report with streams only (`groupingBy`, `counting`, `sorted`, `limit`), keeping U03's tests green |
| 5 | Optional, immutability and functional style | `Optional` for return values (not fields or parameters), `orElse` vs `orElseGet`, `map` and `flatMap`; `List.of` and `copyOf` vs `Collections.unmodifiableList` views; records as immutable data; pure functions and side effects; recursion (base case, call stack, `StackOverflowError`, no tail-call elimination in Java) |
| 6 | Pattern matching and the expression problem | `instanceof` patterns, `switch` patterns over sealed types, nested record patterns, guards; a method on each type vs one `switch` over all the types: which makes adding a type easy and which makes adding an operation easy. **Compare** |
| 7 | Gradle in depth | Tasks and the task graph, the anatomy of `build.gradle.kts`, plugins (`java`, `application`), dependency configurations (`implementation`, `testImplementation`, `runtimeOnly`, `compileOnly`), repositories, the wrapper and why it's committed, toolchains, multi-module builds, packaging a runnable JAR |
| C2 | **Build checkpoint** (60 min) | In the key-value store, replace the per-command `execute` methods with one pattern-matching `switch` over `Command`, keeping U05's tests green, and write the design note (adding a command vs adding an operation); make the log analyzer a runnable JAR |
| 8 | JUnit and AssertJ | Arrange-act-assert, test names, JUnit's assertions vs AssertJ's fluent ones, the lifecycle (`@BeforeEach`, `@AfterEach`), `@Nested`, `@ParameterizedTest` with `@ValueSource`, `@CsvSource` and `@MethodSource`, testing exceptions, choosing cases from a spec (0, 1, many, boundaries), red-green-refactor, naming the bug each test would catch (**prove it**) |
| 9 | Test doubles, Mockito and testable time | Why doubles (slow or non-deterministic dependencies), stubs vs mocks vs fakes, Mockito's `mock`, `when(...).thenReturn`, `verify` and `ArgumentCaptor`, strict stubbing, when not to mock (value objects, your own simple classes); injecting `java.time.Clock`, and a test clock you can move forward |
| 10 | Maven and modules | Reading a `pom.xml` (coordinates, parent POM, dependency management and BOMs), the lifecycle (`validate` through `verify`), scopes (`compile`, `provided`, `runtime`, `test`), Surefire and Failsafe, `mvn dependency:tree` and version conflicts; JPMS basics (`module-info.java`, `requires`, `exports`) and why most applications stay on the classpath |
| C3 | **Build checkpoint** (60 min) | Your own tests from here on: 10+ tests for the log analyzer, including one parameterized test and one Mockito mock; in the key-value store, inject a `Clock` so the expiry tests run without waiting |
| 11 | Dates and regular expressions | `Instant`, `LocalDateTime`, `ZonedDateTime` and `OffsetDateTime`, `Duration` vs `Period`, `DateTimeFormatter` (parsing NGINX's `10/Oct/2026:13:55:36 +0000`), time-zone and daylight-saving traps; `Pattern` and `Matcher`, groups and named groups, greedy vs reluctant, precompiled patterns, catastrophic backtracking |
| 12 | Exceptions in practice and logging | An exception hierarchy for an application, catching at the boundaries, failing fast, wrapping with a cause, never swallowing; SLF4J with Logback, log levels, `{}` placeholders, logging a stack trace, not logging and rethrowing |
| C4 | **Build checkpoint** (60 min) | Clone an open-source project that builds with Maven, run `mvn verify` and explain its `pom.xml` (parent, dependencies and scopes, plugins) in your notes; in the log analyzer, log skipped lines through SLF4J at `DEBUG` with a summary at `INFO` |

</div>

</details>

**Resources for functional Java**

- **Primary:** Dev.java: [Lambda Expressions](https://dev.java/learn/language/fp/lambdas/), [Collections and Streams](https://dev.java/learn/api/collections-and-streams/), [Using Pattern Matching](https://dev.java/learn/language/fp/pattern-matching/), [Refactoring to the Functional Style](https://dev.java/learn/language/fp/refactoring-to-functional-style/).
- [Modern Java in Action (Manning)](https://www.manning.com/books/modern-java-in-action): the best book on streams and lambdas. It dates from 2018 and covers up to Java 10, so take newer features from Dev.java.
- [Oracle: Stream Gatherers](https://docs.oracle.com/en/java/javase/24/core/stream-gatherers.html): the built-in gatherers, and how to write your own.

**Resources for build tools and testing**

- **Primary:** [Gradle Beginner Tutorial](https://docs.gradle.org/current/userguide/part1_gradle_init.html) plus the [JUnit user guide](https://junit.org/) and [Mockito](https://site.mockito.org/) documentation.
- [Maven in 5 Minutes](https://maven.apache.org/guides/getting-started/maven-in-five-minutes.html). Learn to read a Maven build even if you use Gradle, because many employers and open-source projects use Maven.
- Dev.java: [Annotations and Exceptions](https://dev.java/learn/language/annotations-exceptions/), [Dates and Regular Expressions](https://dev.java/learn/api/date-time-regex/), [Modules](https://dev.java/learn/organizing/modules/).
- [Helsinki Java MOOC](https://java-programming.mooc.fi/), Parts 12-14, as optional extra practice.

**On Synapse**

- [Nested & Anonymous Classes; Lambdas](/synapse/programming-languages/java/robust-oop/nested-and-anonymous-classes-and-lambdas) (Java)
- [Functional Java & the Streams API](/synapse/programming-languages/java/advanced/functional-java-and-streams) (Java)
- [Modern Java Idioms & the Type System](/synapse/programming-languages/java/advanced/modern-java-idioms) (Java)
- [Testing, Tooling & Packaging](/synapse/programming-languages/java/advanced/testing-tooling-and-packaging) (Java)
- [Packages, Modules & the Build](/synapse/programming-languages/java/robust-oop/packages-modules-and-the-build) (Java)
- [Dates & Times](/synapse/programming-languages/java/core-libraries/dates-and-times) (Java)

**Build**

- Rewrite your log analyzer's counting and top-10 report using only streams (`groupingBy`, `counting`, `sorted`, `limit`).
- In your key-value store, replace the per-command `execute` methods with one pattern-matching `switch` over the sealed `Command` type. Note what each design makes easy: adding a new command, or adding a new operation over every command.
- Turn both projects into Gradle builds with tests. Test the store's expiry with a fake `Clock` instead of waiting for real time to pass.

**Done when:**

- you can turn a 20-line loop into a readable stream pipeline, and you know when a plain loop is clearer
- `./gradlew build` runs your tests and produces a working JAR

[↑ Back to the path at a glance](#the-path-at-a-glance)

---

## Stage 2: Algorithms, collections and an AI agent (U07-U14)

Most of this stage is data structures and algorithms (DS&A). It is the area most worth over-investing in: it pays off in interviews and in every system you build. U12 breaks it up with a project, an AI agent.

From U06 on, every project is a Gradle or Maven build with tests, the way it would be at work.

### Algorithms resources

These cover U07 to U11, U13 and U14.

- **Primary:** [Princeton Algorithms, Part I](https://www.coursera.org/learn/algorithms-part1) and [Part II](https://www.coursera.org/learn/algorithms-part2) on Coursera, by Sedgewick and Wayne. Free, taught in Java, with graded programming assignments.
- [Algorithms, 4th edition book site](https://algs4.cs.princeton.edu/home/): Java code and notes for every algorithm in the course.
- [Grokking Algorithms, 2nd edition (2024)](https://www.manning.com/books/grokking-algorithms-second-edition): the gentlest illustrated introduction. Read it first if Big-O and recursion feel shaky.
- Math toolkit: [Discrete Mathematics: An Open Introduction (Oscar Levin)](https://discrete.openmathbooks.org/), a free textbook covering logic, proofs, induction, counting and probability. For more depth, [MIT 6.1200J Mathematics for Computer Science (Spring 2024)](https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/) is free, with lecture videos.
- [boot.dev Learn DS&A](https://www.boot.dev/courses/learn-data-structures-and-algorithms-python): 16 chapters that make a good topic checklist.
- Extra graph and number-theory topics: [cp-algorithms](https://cp-algorithms.com/), with clear explanations and proofs. Princeton Part II also covers strongly connected components.
- Practice: [NeetCode](https://neetcode.io/roadmap) (a structured problem roadmap with video solutions) and [LeetCode Top Interview 150](https://leetcode.com/studyplan/top-interview-150/).
- Practice on Synapse: [DSA Helmsman](/synapse/dsa-helmsman/index) (private) has 742 problems in 65 patterns, with an editor and a judge. Its [Pattern Map](/synapse/dsa-helmsman/appendix/the-pattern-map) shows how to recognize each pattern.

**Build across the stage:** your own `ArrayList`, linked list, `HashMap`, binary search tree and min-heap in Java, with JUnit tests. Then solve 100-150 problems, grouped by pattern. You finish that count in [U34](#u34-interview-readiness).

**This stage is done when** you can build a hash map from scratch and solve most medium-level problems in 30-40 minutes.

### U07 Complexity, arrays and two pointers

You learn the math behind Big-O, then the first problem-solving patterns: two pointers and the sliding window. Lessons 1, 2, 5, 8 and 9 are the math toolkit. If your math is rusty, do them first.

<details>
<summary><strong>Lesson plan:</strong> 12 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Exponents and logarithms | Powers of 2 (2^10 ≈ a thousand, 2^20 ≈ a million, 2^30 ≈ a billion), log₂N as "how many times can I halve N", why binary search, balanced trees and heaps are O(log N); estimating before computing |
| 2 | Sums and series | 1 + 2 + … + N = N(N+1)/2 and why a loop over all pairs i < j is O(N²); the geometric sum 1 + 2 + 4 + … + N < 2N and why a doubling array costs amortized O(1) per append |
| 3 | Big-O and the RAM model | Counting operations, time and space, best vs average vs worst case, amortized cost, why constants and lower-order terms drop, the common classes from O(1) to O(N²) |
| 4 | Arrays in memory and dynamic arrays | Contiguous memory and O(1) indexing (address = base + i × size), growing by a factor vs by a constant, copy counts that prove amortized O(1) appends (**prove it**), `ArrayList` growing by 1.5× |
| C1 | **Build checkpoint** (60 min) | `DynamicArray<T>` with geometric growth, a copy counter and your own JUnit tests; the copy count after 1,000 appends, against your prediction |
| 5 | Induction and loop invariants | Base case and inductive step, then a loop invariant (initialization, maintenance, termination) that proves insertion sort and binary search correct |
| 6 | Two pointers | Converging pointers on sorted input, fast and slow pointers, collapsing O(N²) pair loops to O(N), the invariant each pointer move keeps; one classic interview problem guided from brute force to O(N) |
| 7 | Sliding window | Fixed-size and variable-size windows, the window invariant and the shrink condition, counting with a frequency array or a map; one classic interview problem guided from brute force to O(N). **Bug hunt** |
| C2 | **Build checkpoint** (60 min) | For the two-pointer and sliding-window problems solved so far (at least 4 of 8), your own tests that compare each O(N) solution with a brute-force O(N²) version on random inputs |
| 8 | Counting and probability | The product rule, permutations vs combinations, N choose 2, the pigeonhole principle (any hash into M buckets collides beyond M keys); independent events, expected value, the birthday paradox for random 32-bit IDs, a Bloom filter's false-positive rate at an intuitive level |
| 9 | Binary and modular arithmetic | Two's complement (Java's silent `int` overflow), shifts as multiplying and dividing by 2, `>>` vs `>>>`, why `hash & (n - 1)` equals `hash % n` for non-negative hashes only when n is a power of 2 |
| 10 | Elementary sorts and stability | Bubble and insertion sort with their invariants, best and worst cases (insertion sort is O(N) on sorted input), stability and why it matters, `Comparable` vs `Comparator` revisited |
| 11 | Merge sort and quicksort | Divide and conquer, the recursion tree behind O(N log N), merge sort's stability and O(N) extra space, quicksort's partition, its worst case and random pivots; `Arrays.sort` (dual-pivot quicksort for primitives, TimSort, a stable merge sort, for objects) and `Collections.sort`. **Compare** on sorted, random and reversed input |
| 12 | Kadane's algorithm and the Dutch national flag | The maximum subarray in O(N): extend the current run or start again at this element, why a sliding window fails when numbers can be negative, keeping the start and end of the best run. **Bug hunt**: a version that returns 0 when every number is negative. Then sorting three values in one pass: the four regions and their invariant (**prove it**), why the middle pointer stays put after a swap with the right end, and how the same partition helps quicksort when many values are equal |
| C3 | **Build checkpoint** (60 min) | Insertion sort, merge sort and quicksort with comparison counters and your own tests, run on sorted, random and reversed input against your predictions; the running total reaches 8 two-pointer and sliding-window problems |

</div>

</details>

**On Synapse**

- [Time and Space Complexity](/synapse/dsa-helmsman/foundations/complexity-and-correctness/time-complexity) (DSA Helmsman, private)
- [Arrays: Contiguous Memory and Indexing](/synapse/dsa-helmsman/linear-structures/arrays-and-strings/introduction-to-arrays/introduction-to-arrays) (DSA Helmsman, private)
- [Proving Loops Correct](/synapse/dsa-helmsman/algorithms/binary-search/proving-loops-correct/proving-loops-correct) (DSA Helmsman, private)
- [Pattern Two Pointers](/synapse/dsa-helmsman/linear-structures/two-pointers/pattern-two-pointers/pattern-two-pointers) (DSA Helmsman, private)
- [Pattern Fixed Sized Sliding Window](/synapse/dsa-helmsman/linear-structures/sliding-window/pattern-fixed-sized-sliding-window/pattern-fixed-sized-sliding-window) (DSA Helmsman, private)
- [Pattern Variable Sized Sliding Window](/synapse/dsa-helmsman/linear-structures/sliding-window/pattern-variable-sized-sliding-window/pattern-variable-sized-sliding-window) (DSA Helmsman, private)
- [Insertion Sort](/synapse/dsa-helmsman/algorithms/sorting/insertion-sort/insertion-sort) (DSA Helmsman, private)
- [Merge Sort](/synapse/dsa-helmsman/algorithms/sorting/merge-sort/merge-sort) (DSA Helmsman, private)
- [Quicksort](/synapse/dsa-helmsman/algorithms/sorting/quicksort/quicksort) (DSA Helmsman, private)
- [Maximum subarray sum](/synapse/dsa-helmsman/linear-structures/sliding-window/pattern-variable-sized-sliding-window/problems/maximum-subarray-sum/maximum-subarray-sum) (DSA Helmsman problem, private)
- [Dutch National Flag Sort](/synapse/dsa-helmsman/algorithms/sorting/dutch-national-flag-sort/dutch-national-flag-sort) (DSA Helmsman, private)

**Build:** a dynamic array, three sorting algorithms with comparison counters, and 8 two-pointer and sliding-window problems with your own tests.

### U08 Hashing, prefix sums and binary search

You learn how a hash table really works, then two tools that turn slow scans into fast lookups.

<details>
<summary><strong>Lesson plan:</strong> 7 lessons and 2 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Hash functions and hash tables | A hash function maps keys to buckets, what makes a hash function good, `String.hashCode`'s polynomial, a bucket index from the hash (`% n` and `& (n - 1)`), why collisions are certain (pigeonhole) |
| 2 | Collisions, load factor and resizing | Separate chaining vs open addressing (linear probing, tombstones), the load factor, resizing and rehashing at amortized O(1), the O(N) worst case and hash flooding, the `equals`/`hashCode` contract inside a bucket |
| 3 | Hashing patterns | Frequency maps, two-sum with a map of complements, grouping by a computed key (anagrams), sets for membership and deduplication, an array of 26 counters vs a map, trading space for time. **Compare** |
| C1 | **Build checkpoint** (60 min) | `ChainedHashMap<K, V>` with `put`, `get`, `remove` and resizing at a load factor, with your own tests, including a key type with a deliberately bad `hashCode` |
| 4 | Prefix sums | Prefix arrays and O(1) range sums, a prefix sum plus a hash map for "subarray sum equals k" in O(N), why a sliding window fails on negative numbers, 2D prefix sums; difference arrays, the reverse idea: O(1) per range update (add at the start, subtract just after the end), then one prefix-sum pass for the final values |
| 5 | Binary search invariants | The sorted precondition, closed `[lo, hi]` vs half-open `[lo, hi)` and the loop condition each one needs, overflow-safe midpoints (Java's `int` wraps silently), lower and upper bounds, `Arrays.binarySearch`'s negative result, the 2-element trace (**prove it**). **Bug hunt**: the loop that never ends |
| 6 | Binary search on the answer | A monotonic feasibility predicate over the answer space, choosing the bounds, Koko eating bananas and shipping packages within D days, O(N log range); one realistic interview problem guided from its brute-force bottleneck |
| 7 | Binary search on matrices and rotated arrays | A fully sorted matrix searched as one long array in O(log(M × N)), a matrix with sorted rows and sorted columns searched from the top-right corner in O(M + N), and why each method needs its own kind of order (**Compare**); a rotated sorted array: finding the minimum, then a target, because at least one half is always sorted, and why duplicates can push it to O(N) |
| C2 | **Build checkpoint** (60 min) | Lower-bound and upper-bound binary search with your own tests (empty, 1 and 2 elements, all equal, the target missing at either end), plus one "binary search on the answer" problem; the running total reaches 8 problems |

</div>

</details>

**On Synapse**

- [Hash Tables: Computing an Index from a Key](/synapse/dsa-helmsman/linear-structures/hashing/introduction-to-hash-tables/introduction-to-hash-tables) (DSA Helmsman, private)
- [Separate Chaining](/synapse/dsa-helmsman/linear-structures/hashing/separate-chaining/separate-chaining) (DSA Helmsman, private)
- [Linear Probing](/synapse/dsa-helmsman/linear-structures/hashing/linear-probing/linear-probing) (DSA Helmsman, private)
- [Pattern Counting](/synapse/dsa-helmsman/linear-structures/hashing/pattern-counting/pattern-counting) (DSA Helmsman, private)
- [Pattern Prefix Sum](/synapse/dsa-helmsman/linear-structures/prefix-sum/pattern-prefix-sum/pattern-prefix-sum) (DSA Helmsman, private)
- [Binary Search](/synapse/dsa-helmsman/algorithms/binary-search/binary-search/binary-search) (DSA Helmsman, private)
- [Lower Bound](/synapse/dsa-helmsman/algorithms/binary-search/lower-bound/lower-bound) (DSA Helmsman, private)
- [Pattern Minimum Predicate Search](/synapse/dsa-helmsman/algorithms/binary-search/pattern-minimum-predicate-search/pattern-minimum-predicate-search) (DSA Helmsman, private)
- [2D Binary Search](/synapse/dsa-helmsman/algorithms/binary-search/2d-binary-search/2d-binary-search) (DSA Helmsman, private)
- [Staircase Search](/synapse/dsa-helmsman/algorithms/binary-search/staircase-search/staircase-search) (DSA Helmsman, private)
- [Sorted Rotated Array](/synapse/dsa-helmsman/algorithms/binary-search/sorted-rotated-array/sorted-rotated-array) (DSA Helmsman, private)

**Build:** your own hash map with chaining and resizing, lower-bound and upper-bound binary search, and 8 problems. At least one of the problems is a "binary search on the answer".

### U09 Linked lists, stacks, queues and monotonic structures

You learn the linear structures, and the pointer tricks that interviewers like to ask about.

<details>
<summary><strong>Lesson plan:</strong> 7 lessons and 2 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Linked lists in memory | Nodes and references (an object holding a `next` reference; the GC reclaims removed nodes), singly vs doubly linked, pointer chasing and cache misses vs contiguous arrays, a dummy (sentinel) node that removes the head's edge cases, Java's `LinkedList` vs `ArrayList` |
| 2 | Pointer manipulation I | In-place reversal with the three-pointer invariant (`prev`, `curr`, `next`), merging two sorted lists behind a dummy node, removing the n-th node from the end with a gap of n, finding the middle with fast and slow pointers |
| 3 | Pointer manipulation II: cycles | Floyd's tortoise and hare, why they meet inside the cycle, the proof that restarting one pointer at the head finds the cycle's entrance, the cycle's length. **Bug hunt**: a reversal that loses the rest of the list |
| C1 | **Build checkpoint** (60 min) | `SinglyLinkedList<T>` with a dummy head, in-place reversal, cycle detection and the cycle's entrance, with your own tests (empty, one node, a cycle back to the head) |
| 4 | Stacks, queues and circular buffers | LIFO and FIFO, `ArrayDeque` as a stack and as a queue (and why not `Stack`), a circular buffer with head, tail and count (modular arithmetic), telling full from empty, expression parsing: balanced brackets and evaluating postfix |
| 5 | Monotonic stacks | The decreasing-stack invariant, next greater element, why each element is pushed and popped at most once so the whole pass is O(N) (**prove it**), the largest rectangle in a histogram |
| 6 | Monotonic deques | The sliding-window maximum with a deque, keeping the invariant at both ends, vs a heap at O(N log k). **Compare**; one interview medium with a monotonic stack, guided without spoilers |
| 7 | Designing a structure: min stack and LFU cache | Combining simple structures so that every operation is O(1): a stack that also returns its minimum (store the minimum so far with each element); an LRU cache from a hash map plus a doubly linked list, as the stepping stone; an LFU cache with one list per use count and the lowest count tracked, where ties evict the least recently used key |
| C2 | **Build checkpoint** (60 min) | A generic fixed-capacity `CircularQueue<T>` with your own tests (wrap-around, full, empty, capacity 1); the running total reaches 6 monotonic-stack problems |

</div>

</details>

**On Synapse**

- [Singly Linked Lists: Order Kept by Pointers](/synapse/dsa-helmsman/linear-structures/linked-lists/singly-linked-list/introduction-to-singly-linked-lists/introduction-to-singly-linked-lists) (DSA Helmsman, private)
- [Pattern Reversal in Singly Linked Lists](/synapse/dsa-helmsman/linear-structures/linked-lists/singly-linked-list/pattern-reversal/pattern-reversal) (DSA Helmsman, private)
- [Pattern Fast and Slow Pointers](/synapse/dsa-helmsman/linear-structures/linked-lists/singly-linked-list/pattern-fast-and-slow-pointers/pattern-fast-and-slow-pointers) (DSA Helmsman, private)
- [Detecting Cycle in Singly Linked Lists](/synapse/dsa-helmsman/linear-structures/linked-lists/singly-linked-list/detecting-cycle-in-singly-linked-lists/detecting-cycle-in-singly-linked-lists) (DSA Helmsman, private)
- [Stacks: Last In, First Out](/synapse/dsa-helmsman/linear-structures/stacks/introduction-to-stacks/introduction-to-stacks) (DSA Helmsman, private)
- [Queues: First In, First Out](/synapse/dsa-helmsman/linear-structures/queues/introduction-to-queues/introduction-to-queues) (DSA Helmsman, private)
- [Pattern Next Closest Occurrence](/synapse/dsa-helmsman/linear-structures/stacks/pattern-next-closest-occurance/pattern-next-closest-occurance) (DSA Helmsman, private)
- [Pattern: Monotonic Deque](/synapse/dsa-helmsman/linear-structures/queues/pattern-monotonic-deque/pattern-monotonic-deque) (DSA Helmsman, private)
- [Design a Min Stack](/synapse/dsa-helmsman/linear-structures/stacks/design/problems/design-a-min-stack/design-a-min-stack) (DSA Helmsman problem, private)
- [Design an LFU Cache](/synapse/dsa-helmsman/linear-structures/hashing/design/problems/lfu-cache/lfu-cache) (DSA Helmsman problem, private)

**Build:** a linked list with reversal and cycle detection, a fixed-size circular queue, and 6 monotonic-stack problems.

### U10 Trees, heaps and tries

You learn to think recursively, then use that on trees, heaps and prefix trees (tries).

<details>
<summary><strong>Lesson plan:</strong> 8 lessons and 2 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Recursion | Tracing the call stack, base cases, top-down (passing state down) vs bottom-up (returning values up), the exponential blow-up of naive Fibonacci, memoization as a first taste of dynamic programming |
| 2 | Binary trees and traversals | Nodes and children, preorder, inorder and postorder DFS (recursive, then iterative with a stack), level-order BFS with a queue, height and depth |
| 3 | Tree problems | The diameter (return a height, track the best path), the lowest common ancestor, path sums; deciding what to return and what to pass down |
| 4 | Binary search trees | The ordering invariant, search, insert and delete (three cases, the successor), the validation trap of checking only a node's children (**prove it**), skewed trees and O(N), AVL and red-black intuition, rotations, `TreeMap`. **Bug hunt**: a validator that accepts a broken tree |
| C1 | **Build checkpoint** (60 min) | `BinarySearchTree<K extends Comparable<K>>` with insert, contains, delete, in-order traversal and `isValid`, with your own tests, including the counterexample from Lesson 4 |
| 5 | Tries | Children as an array vs a map (the memory trade-off), insert, search and `startsWith`, autocomplete by collecting a subtree, wildcard search, prefix queries vs a `HashMap` or a sorted set |
| 6 | Heaps | A complete binary tree in an array (2i + 1, 2i + 2, (i - 1) / 2), sift-up and sift-down, O(log N) insert and extract, why bottom-up `heapify` is O(N), `PriorityQueue` (a min-heap by default, a comparator for max); heapsort: build a max-heap in place, then move the root to the end again and again, O(N log N) even in the worst case with O(1) extra space, but not stable |
| 7 | Heap patterns | Top-K with a size-k heap, merging k sorted lists, two heaps for a running median (the balance invariant). **Compare**: sort vs heap vs quickselect for top-K; then a two-heaps or trie design problem, with time and space explained before any Java |
| 8 | Two trees at once, and building a tree | Walking two trees together with one recursive call per pair of nodes (same tree, symmetric tree, subtree of another tree); rebuilding a tree from its preorder and inorder traversals, with a map of inorder positions for O(N), and why preorder alone is not enough (**prove it**); serializing a tree with markers for missing children, and reading it back |
| C2 | **Build checkpoint** (60 min) | `MinHeap<T>` with sift-up, sift-down and bottom-up `heapify`, and a running-median class built on two heaps, both with your own tests; the running total reaches 8 tree problems (implementing a trie counts as one) |

</div>

</details>

**On Synapse**

- [Recursion: Calls, Base Cases and Cost](/synapse/dsa-helmsman/foundations/recursion/recursion-concepts/recursion-concepts) (DSA Helmsman, private)
- [Binary Trees: Structure, Terminology and Types](/synapse/dsa-helmsman/trees-and-graphs/binary-trees/introduction-to-binary-trees/introduction-to-binary-trees) (DSA Helmsman, private)
- [Recursive Traversals in Binary Trees](/synapse/dsa-helmsman/trees-and-graphs/binary-trees/recursive-traversals-in-binary-trees/recursive-traversals-in-binary-trees) (DSA Helmsman, private)
- [Binary Search Trees: The Ordering Property](/synapse/dsa-helmsman/trees-and-graphs/binary-search-trees/introduction-to-binary-search-trees/introduction-to-binary-search-trees) (DSA Helmsman, private)
- [Tries: Looking Up Words by Prefix](/synapse/dsa-helmsman/trees-and-graphs/tries/introduction-to-tries) (DSA Helmsman, private)
- [Heaps and Priority Queues](/synapse/dsa-helmsman/trees-and-graphs/heaps/introduction-to-heaps/introduction-to-heaps) (DSA Helmsman, private)
- [Pattern Top K Elements](/synapse/dsa-helmsman/trees-and-graphs/heaps/pattern-top-k-elements/pattern-top-k-elements) (DSA Helmsman, private)
- [Heapsort](/synapse/dsa-helmsman/trees-and-graphs/heaps/heapsort/heapsort) (DSA Helmsman, private)
- [Pattern Simultaneous Tree Traversal](/synapse/dsa-helmsman/trees-and-graphs/binary-trees/pattern-simultaneous-traversal/pattern-simultaneous-traversal) (DSA Helmsman, private)
- [Constructing a Binary Tree](/synapse/dsa-helmsman/trees-and-graphs/binary-trees/constructing-a-binary-tree/constructing-a-binary-tree) (DSA Helmsman, private)

**Build:** a binary search tree, a min-heap, a running-median class, and 8 tree problems. A trie counts as one of them.

### U11 Java collections under the hood

You open up the JDK's own collections and read their source: `ArrayList`, `HashMap`, `TreeMap` and `ConcurrentHashMap`.

<details>
<summary><strong>Lesson plan:</strong> 6 lessons and 2 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | `ArrayList` vs `LinkedList` | `elementData`, size vs capacity, `grow` adding half the old capacity (`oldCapacity >> 1`), `System.arraycopy`, `modCount`, a comparison with your `DynamicArray`; why `LinkedList` is almost always slower: pointer chasing, cache misses and per-node overhead; exercise: annotate `ArrayList.grow` |
| 2 | `HashMap` internals I | The `hash()` spreader (XOR with the upper 16 bits), `(n - 1) & hash` and why the capacity is a power of 2 (**prove it**), `tableSizeFor`, a walk through `putVal` and `getNode`; exercise: annotate `HashMap.putVal` |
| 3 | `HashMap` internals II | The 0.75 load factor and the threshold, resizing by doubling and the lo/hi split, a bucket turning into a tree at 8 entries only once the table has 64 buckets (resizing first below that: **prove it**), back to a list at 6, hash flooding, and when trees cap lookups at O(log N): only if the colliding keys are `Comparable` (a missing key among equal hashes that aren't `Comparable` still means searching the whole tree) |
| 4 | `TreeMap`, `LinkedHashMap` and `PriorityQueue` | The sequenced interfaces (Java 21: `SequencedCollection`, `getFirst`, `getLast`, `reversed`), `NavigableMap` (`floorKey`, `ceilingKey`, `subMap`), the red-black tree behind `TreeMap`, a comparator inconsistent with `equals` (**Bug hunt**: the `TreeSet` that drops "duplicates"), insertion vs access order, `removeEldestEntry` for an LRU cache, `PriorityQueue`'s array heap and its unsorted iteration order |
| C1 | **Build checkpoint** (60 min) | Give the key-value store a maximum number of keys, evicting the least recently used with an access-ordered `LinkedHashMap`, with your own tests (which commands count as an access, expiry vs eviction); bring your annotations of `ArrayList.grow` and `HashMap.putVal` |
| 5 | Thread safety, just enough | Two threads sharing a `HashMap` (lost updates, corrupted buckets), a lock for mutual exclusion with `synchronized`, compare-and-swap as one atomic hardware instruction, visibility in one sentence; the full depth comes in U16 and U36 |
| 6 | `ConcurrentHashMap` | One global lock (`Collections.synchronizedMap`) vs per-bin locking, CAS into empty bins, `synchronized` on a bin's head node, lock-free `get` through `volatile` reads, counting with striped cells, atomic `compute`, `computeIfAbsent` and `merge` vs check-then-act, no `null` keys or values. **Compare**; check: "Pick the right collection" in 4 production scenarios |
| C2 | **Build checkpoint** (60 min) | A word-frequency counter fed by 4 threads, three ways: a `HashMap`, a synchronized map and `ConcurrentHashMap.merge`; your own tests prove the two correct versions exact and show the `HashMap` losing counts (repeated until it does), then time the correct two against your prediction |

</div>

</details>

**Resources:** the [algorithms resources](#algorithms-resources), plus [Oracle: Creating Sequenced Collections, Sets, and Maps](https://docs.oracle.com/en/java/javase/25/core/creating-sequenced-collections-sets-and-maps.html).

**On Synapse**

- [The Collections Framework](/synapse/programming-languages/java/core-libraries/the-collections-framework) (Java)
- [equals & hashCode](/synapse/programming-languages/java/core-libraries/equals-and-hashcode) (Java)

**Build:** LRU eviction for your key-value store, and a word counter that four threads feed at once.

### U12 AI agent build

You build a small coding agent: a program that lets a language model call tools in a loop until a task is done.

<details>
<summary><strong>Lesson plan:</strong> 6 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | LLMs for developers | Tokens and tokenization, context windows, system vs user messages, temperature and sampling, a stateless API (you resend the conversation each time), pricing per token, what a model can't do (remember, run code, see your files) |
| 2 | Calling an LLM API from Java | Just enough HTTP (method, headers, JSON body, status codes; the depth comes in U20), the Messages API's shape, an official SDK vs `HttpClient`, the API key from an environment variable (never in code or Git), errors and rate limits (401, 429, 5xx), timeouts and a first retry with backoff. **Compare**: SDK vs raw HTTP |
| 3 | Structured output | Asking for JSON, JSON Schema, mapping the reply to records with Jackson, never trusting model output: validating it and handling a malformed reply |
| C1 | **Build checkpoint** (60 min) | A command-line chat that keeps the conversation, reads the key from the environment, shows the tokens used per turn and has one command whose reply maps to a record, with your own tests (the API client mocked) |
| 4 | Tool calling | Tool definitions (name, description, input schema), the tool-use and tool-result exchange, dispatching a call to Java code (a sealed `Tool` type and a `switch`), returning errors as tool results |
| 5 | Sandboxing tools | Restricting file tools to one working folder (`Path.normalize`, `toRealPath`, `Path.startsWith` rather than string prefixes), `..` and symbolic-link escapes, running commands with `ProcessBuilder` under a timeout and an allowlist, prompt injection through file contents. **Bug hunt**: a sandbox check on string prefixes |
| C2 | **Build checkpoint** (60 min) | The sandboxed tools as plain Java, before any model calls them: list, read and write files and run a Java program inside the sandbox folder, with your own tests for every escape attempt |
| 6 | The agent loop and its cost | Call the model, run the requested tools, append the results, repeat until the model finishes or an iteration limit stops it (**prove it**); logging each turn; counting tokens, budgets and prompt caching |
| C3 | **Build checkpoint** (60 min) | Wire the tools into the loop: the agent fixes a planted bug that a failing test reveals, within an iteration limit, and never writes outside the sandbox |

</div>

</details>

**Resources**

- **Primary:** [LangChain4j: Tools (Function Calling)](https://docs.langchain4j.dev/tutorials/tools), then [Agents and Agentic AI](https://docs.langchain4j.dev/tutorials/agents) (its agentic module is marked experimental).
- [Spring AI reference](https://docs.spring.io/spring-ai/reference/) (2.1 is current): see [Chat Client API](https://docs.spring.io/spring-ai/reference/api/chatclient.html) and [Tool Calling](https://docs.spring.io/spring-ai/reference/api/tools.html). Choose this if you plan to live in Spring.
- [Anthropic Java SDK](https://github.com/anthropics/anthropic-sdk-java): the official SDK for the Claude API, useful for building the loop by hand without a framework.
- [boot.dev Build an AI Agent](https://www.boot.dev/courses/build-ai-agent-python): read it for the design (LLMs, functions, function calling, the agent loop) and write your version in Java.

**Build:** a command-line coding agent that can list, read and write files and run a Java program inside a sandbox folder, looping until it fixes a planted bug. Model calls cost money, so set a spending limit on the API account first.

### U13 Graphs and backtracking

★ Expert unit. You learn to model a problem as a graph, then pick the right algorithm for it. Backtracking, the search that tries a choice and undoes it, closes the unit.

<details>
<summary><strong>Lesson plan:</strong> 10 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Graphs and their representations | Vocabulary (directed, undirected, weighted, degree, path, cycle, component, DAG), adjacency lists vs an adjacency matrix (space and time), implicit graphs (grids, state spaces), modeling a problem as a graph |
| 2 | Breadth-first search | A queue and a visited set (marking on enqueue), shortest paths in unweighted graphs, a parent array to rebuild the path, multi-source BFS, BFS on a grid; tracing a 5-node graph |
| 3 | Depth-first search and cycles | Recursive and iterative DFS, connected components, cycle detection in undirected graphs (the parent check) vs directed graphs (white, gray and black), deep recursion and `StackOverflowError` |
| C1 | **Build checkpoint** (60 min) | A `Graph` on adjacency lists, BFS with shortest-path reconstruction, and DFS with components and directed-cycle detection, with your own tests |
| 4 | Topological sort | DAGs, Kahn's algorithm with an in-degree queue, reversed DFS postorder, detecting a cycle from the nodes left over, modeling course schedules and the alien dictionary |
| 5 | Dijkstra | Relaxation, a min-heap with lazy deletion of stale entries, O((V + E) log V), why negative edges break it, shown with 3 nodes (**prove it**); 0-1 BFS with a deque. **Bug hunt**: marking a node visited when it's pushed |
| 6 | Bellman-Ford and Floyd-Warshall | Relaxing every edge V - 1 times, detecting a negative cycle, Floyd-Warshall's dynamic programming over intermediate nodes in O(V³), choosing among BFS, 0-1 BFS, Dijkstra, Bellman-Ford and Floyd-Warshall. **Compare** |
| C2 | **Build checkpoint** (60 min) | Kahn's topological sort, Dijkstra with path reconstruction, and Bellman-Ford with negative-cycle detection, with your own tests (the 3-node counterexample included) |
| 7 | Union-find and minimum spanning trees | Disjoint sets with path compression and union by rank (near-constant time), connectivity queries, Kruskal (sorted edges plus union-find) vs Prim (a heap), and when each fits |
| 8 | Backtracking | Choose, explore, unchoose; the state-space tree; subsets, permutations and combinations; skipping duplicates in sorted input; pruning (N-Queens, combination sum); exponential cost and a working idea of P vs NP |
| 9 | Modeling hard problems | One hard graph or backtracking problem: the nodes, edges and weights defined before any code, then the algorithm chosen and justified (**try first**) |
| 10 | Strongly connected components and graph extras | Strongly connected components with Kosaraju (two DFS passes) or Tarjan (low-link values), the condensation DAG, bipartite checks by 2-coloring with BFS, bridges and articulation points (single points of failure in a network), A* as Dijkstra with an admissible heuristic on a grid |
| C3 | **Build checkpoint** (60 min) | Union-find with path compression and union by rank, and an N-Queens counter with pruning (nodes visited with and without it), with your own tests; the running total reaches 10 graph and backtracking problems |

</div>

</details>

**On Synapse**

- [Graphs: Modeling Many-to-Many Relationships](/synapse/dsa-helmsman/trees-and-graphs/graphs/introduction-to-graphs/introduction-to-graphs) (DSA Helmsman, private)
- [Traversing a Graph](/synapse/dsa-helmsman/trees-and-graphs/graphs/traversing-a-graph/traversing-a-graph) (DSA Helmsman, private)
- [Cycle Detection](/synapse/dsa-helmsman/trees-and-graphs/graphs/cycle-detection/cycle-detection) (DSA Helmsman, private)
- [Topological Sort](/synapse/dsa-helmsman/trees-and-graphs/graphs/topological-sort/topological-sort) (DSA Helmsman, private)
- [Single Source Shortest Path](/synapse/dsa-helmsman/trees-and-graphs/graphs/single-source-shortest-path/single-source-shortest-path) (DSA Helmsman, private)
- [All Pairs Shortest Path](/synapse/dsa-helmsman/trees-and-graphs/graphs/all-pairs-shortest-path/all-pairs-shortest-path) (DSA Helmsman, private)
- [Disjoint Set Union](/synapse/dsa-helmsman/trees-and-graphs/advanced-graphs/disjoint-set-union/disjoint-set-union) (DSA Helmsman, private)
- [Minimum Spanning Trees](/synapse/dsa-helmsman/trees-and-graphs/advanced-graphs/minimum-spanning-tree/mst-theory) (DSA Helmsman, private)
- [Backtracking: Choose, Check and Undo](/synapse/dsa-helmsman/algorithms/backtracking/introduction-to-backtracking/introduction-to-backtracking) (DSA Helmsman, private)
- [Strongly Connected Components](/synapse/dsa-helmsman/trees-and-graphs/advanced-graphs/strongly-connected-components/strongly-connected-components) (DSA Helmsman, private)

**Build:** a graph class with BFS, DFS, topological sort and shortest paths, a union-find, an N-Queens counter, and 10 graph and backtracking problems.

### U14 Greedy, intervals, strings and range queries

★ Expert unit. You learn when a greedy choice is safe, how to search text quickly, and how to answer range questions on data that changes.

<details>
<summary><strong>Lesson plan:</strong> 7 lessons and 2 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | When greedy works | The greedy-choice property and optimal substructure, change-making with coins {1, 3, 4} for 6 (**prove it**), the exchange argument (activity selection), finding the counterexample to a greedy idea that looks right; reachability: the jump game in O(N) by tracking the farthest index you can reach, then the fewest jumps |
| 2 | Intervals and sweep lines | Sorting by start vs by end, merging and inserting intervals, removing the fewest overlaps (greedy by end), meeting rooms II with a min-heap vs a sweep over +1 and -1 events. **Bug hunt**: the order of events at equal times |
| 3 | String matching I | Naive matching in O(N × M), Rabin-Karp's rolling polynomial hash, modular arithmetic without overflowing a `long`, spurious hits and verifying them, choosing the base and the modulus |
| 4 | String matching II: KMP | The prefix function (LPS array) built by hand for `"ABABAC"`, the search that never moves back in the text, why the whole match runs in O(N + M) |
| C1 | **Build checkpoint** (60 min) | KMP from scratch (the LPS array, then the search) and Rabin-Karp, with your own tests (overlapping matches, an empty pattern, a pattern longer than the text, a forced hash collision) checked against `String.indexOf` |
| 5 | Fenwick trees | Prefix sums with point updates, the low bit `i & -i` (two's complement again), the update and query loops, 1-based indexing, O(N) construction, range sums as a difference of two prefixes |
| 6 | Segment trees | The array layout (1-based, 4N slots), recursive build, query and update for sum, min and max, tracing a range query over 8 elements, lazy propagation for range updates. **Compare**: prefix sums vs Fenwick tree vs segment tree |
| 7 | Randomized algorithms and number theory | Quickselect with a random pivot (expected O(N) for the k-th largest element), the Fisher-Yates shuffle and why the naive swap is biased, reservoir sampling from a stream of unknown length, GCD by Euclid's algorithm, the sieve of Eratosthenes, fast modular exponentiation by squaring. **Compare**: quickselect vs a heap for top-K |
| C2 | **Build checkpoint** (60 min) | A Fenwick tree from scratch with your own tests, checked against brute force on random operations (a segment tree is the stretch goal); the running total reaches 6 interval and greedy problems |

</div>

</details>

**On Synapse**

- [Greedy Algorithms: When the Local Choice Is Safe](/synapse/dsa-helmsman/algorithms/greedy/introduction-to-greedy-algorithms) (DSA Helmsman, private)
- [Jump Game II](/synapse/dsa-helmsman/algorithms/greedy/pattern-reachability/problems/jump-game-ii/jump-game-ii) (DSA Helmsman problem, private)
- [Pattern Interval Merging](/synapse/dsa-helmsman/algorithms/intervals/pattern-interval-merging/pattern-interval-merging) (DSA Helmsman, private)
- [Pattern Maximum Overlap](/synapse/dsa-helmsman/algorithms/intervals/pattern-maximum-overlap/pattern-maximum-overlap) (DSA Helmsman, private)
- [String Matching: Rolling Hash, Prefix Function and Z-Array](/synapse/dsa-helmsman/advanced-topics/string-matching/introduction-to-string-matching) (DSA Helmsman, private)
- [Pattern Quickselect](/synapse/dsa-helmsman/algorithms/sorting/pattern-quickselect/pattern-quickselect) (DSA Helmsman, private)
- [Number Theory Basics: Digits, GCD, Divisors and Primes](/synapse/dsa-helmsman/foundations/maths/introduction-to-number-theory-basics) (DSA Helmsman, private)

**Build:** the KMP and Rabin-Karp string searches, a Fenwick tree, and 6 interval and greedy problems.

[↑ Back to the path at a glance](#the-path-at-a-glance)

---

## Stage 3: Projects, operating systems and networking (U15-U21)

This stage explains the machine your Java code runs on, and the network it talks through. It starts with two projects of your own, and a short C refresher follows them.

### Operating systems resources

These cover the second half of U02, and U16 to U18.

- **Primary:** [Operating Systems: Three Easy Pieces (OSTEP)](https://pages.cs.wisc.edu/~remzi/OSTEP/), free to read online. Its three parts (virtualization, concurrency and persistence) match these units closely.
- [The Linux Programming Interface (Michael Kerrisk, 2010)](https://man7.org/tlpi/): the reference for Linux system programming. Read the chapters on processes, signals, memory mappings and sockets as you need them.
- [CMU 15-213: Introduction to Computer Systems](https://www.cs.cmu.edu/~213/), with the textbook *Computer Systems: A Programmer's Perspective*, if you want the machine-level view (caches, the memory hierarchy, linking) in depth.
- [Systems Performance, 2nd edition (Brendan Gregg, 2020)](https://www.brendangregg.com/systems-performance-2nd-edition-book.html): for later, when you do production performance work.

**Practice:** run `strace -f -c java Hello` and explain the main groups of system calls a tiny Java program makes. Then read `/proc/<pid>/status` and `/proc/<pid>/maps` for a running Java process, and match what you see to OSTEP's chapters on address spaces.

### Networking resources

These cover U19 to U21, and the network lessons of U37 and U41.

- **Primary:** [Computer Networking: A Top-Down Approach (Kurose and Ross, 9th edition, 2025)](https://gaia.cs.umass.edu/kurose_ross/index.php). The authors also make their [video lectures](https://gaia.cs.umass.edu/kurose_ross/lectures.php) available to anyone (recorded for the 8th edition, being updated for the 9th). Their [Wireshark labs](https://gaia.cs.umass.edu/kurose_ross/wireshark.php) are free, covering HTTP, DNS, TCP, UDP, IP, NAT and TLS.
- Free textbook alternative: [Computer Networking: Principles, Protocols and Practice (Olivier Bonaventure)](https://www.computer-networking.info/), an open-source ebook.
- [High Performance Browser Networking (Ilya Grigorik)](https://hpbn.co/): readable free online. The best book on latency, TCP, TLS and HTTP/2 performance.
- [Beej's Guide to Network Programming](https://beej.us/guide/bgnet/): sockets from first principles in C. After the [C refresher](#c-refresher-before-u16), it shows exactly what Java's `Socket` and `ServerSocket` wrap.
- [Linux kernel networking documentation](https://www.kernel.org/doc/html/latest/networking/index.html): the reference when you study the kernel network stack.

**Practice:** do the Wireshark labs for HTTP, DNS, TCP and TLS. After the C refresher, also write a TCP echo server in C from Beej's guide and the same server in Java. Run both under `strace -f -e trace=network` to compare the system calls each one makes.

**The operating systems and networking units are done when** you can explain what happens when your Java service accepts a connection, reads a request, reads a file and replies. Your explanation should go from system calls to packets on the wire.

### U15 Site generator and personal project

First you build a static site generator, which turns Markdown files into a website. Then you choose, plan and ship a project of your own.

<details>
<summary><strong>Lesson plan:</strong> 6 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Markdown and parsing into a tree | Block structure (headings, paragraphs, lists, code blocks) vs inline structure (links, emphasis, inline code), a node tree as a sealed `Node` type with records, parsing blocks line by line |
| 2 | Inline parsing and rendering | Parsing nested emphasis and links with recursion, rendering the tree to HTML with a `switch` over the sealed type, escaping `&`, `<`, `>` and quotes, filling a page template's placeholders. **Bug hunt**: text that reaches the page unescaped |
| 3 | The site pipeline | Walking directories with `Files.walk` (and closing the stream), mirroring `content/` into `public/`, copying static assets, links between pages, cleaning the output folder without deleting the wrong thing, one bad file not stopping the build |
| C1 | **Build checkpoint** (60 min) | The Markdown parser and the HTML renderer, block and inline elements, with your own tests for each stage |
| 4 | What makes a unit test valuable | Protection against regressions, resistance to refactoring, fast feedback and maintainability; testing behavior, not implementation; golden-file tests and their cost; the test you'd delete (**prove it**); your own parser vs commonmark-java. **Compare** your parser with commonmark-java on 10 tricky inputs |
| C2 | **Build checkpoint** (60 min) | The whole generator: a content folder becomes a linked HTML site through a template, with its static assets; then score five of your tests on the four properties, and rewrite or delete the weakest |
| 5 | Scoping a personal project | Picking something you'll use, a scope you can finish in 2-4 weeks, vertical slices, requirements as a short README first (problem, users, commands, non-goals), which then becomes the spec for each build |
| 6 | Layout, dependencies and history | Project layout and packages, choosing a dependency (maintenance, licence, transitive dependencies), pinned versions, tests for the core logic, small commits with good messages, tidying with interactive rebase before pushing, a tagged release |
| C3 | **Build checkpoints** (60 min each) | The personal project in slices C3a, C3b, … (usually 6-10), each taken from your README's next slice; the last adds a README for users and a tagged release on GitHub |

</div>

</details>

**Resources**

- [commonmark-java](https://github.com/commonmark/commonmark-java): the standard Java Markdown parser. Write a simple parser yourself first, then compare.
- [JUnit](https://junit.org/): JUnit 6 is the current generation; its user guide is linked from the home page.
- [Dev.java: file I/O](https://dev.java/learn/api/io/)
- [Gradle Beginner Tutorial](https://docs.gradle.org/current/userguide/part1_gradle_init.html): six short parts from `gradle init` to a working build.

**Build**

- A generator that turns a `content/` folder of Markdown files into a linked HTML site using a template, with unit tests for the parser.
- A personal project with a scope you can finish in 2-4 weeks. Ideas: a personal finance CLI (with money in `BigDecimal`), a habit tracker, a file deduplicator or a broken-link checker for websites. Pick something you will actually use.

### C refresher (before U16)

This is not a numbered unit. You learn just enough C for the operating systems and networking units, from scratch. U17, Lesson 6 (memory allocators) and U19, Lesson 5 (sockets) need it most. If you already know C, skip it.

<details>
<summary><strong>Lesson plan:</strong> 5 lessons and 2 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | From source to process | `gcc` compiling and linking to machine code (vs `javac` and the JVM), `-Wall -Wextra -g`, `main` and exit codes, `printf` formats, integer types and `sizeof`, headers and prototypes, undefined behavior in one example (signed overflow) |
| 2 | Pointers and addresses | Memory as numbered lockers, `&` and `*`, passing an address so that a function can change the caller's variable, `NULL`, pointers to pointers, a swap that works in C and can't in Java |
| 3 | Arrays, strings and structs | An array argument as a pointer to its first element, pointer arithmetic, no bounds checks (AddressSanitizer catches the overflow), strings as `char` arrays ending in `'\0'`, `strlen` vs `sizeof`, structs copied by value, `.` vs `->`. **Bug hunt**: the string with no room for its `'\0'` |
| C1 | **Build checkpoint** (60 min) | A word counter that reads lines with `fgets` into a fixed buffer and counts lines, words and characters like `wc`, with structs and no heap; clean under `-Wall -Wextra` and AddressSanitizer |
| 4 | The heap by hand | `malloc`, `calloc`, `realloc` and `free`, who owns a block, the four classic bugs (leak, use after free, double free, overflow) and what each looks like under `-fsanitize=address`, what the JVM's collector does for you |
| 5 | System calls from C | File descriptors, `open`, `read`, `write` and `close`, `errno` and `perror`, reads and writes that do less than you asked, `fork`, `exec` and `wait` at a glance, watching it all with `strace` |
| C2 | **Build checkpoint** (60 min) | A growable `int` array (`push`, `get`, `free`) with doubling capacity, then a small `cat` built on `read` and `write` that handles short writes; both clean under AddressSanitizer |

</div>

</details>

**Resources:** [Beej's Guide to C Programming](https://beej.us/guide/bgc/), free online.

**Build:** a small word counter like `wc`, a growable `int` array, and a small `cat` built on system calls. Write the C yourself. An AI agent can write the tests and the `Makefile`.

### U16 CPU scheduling and concurrency in the OS

★ Expert unit. You learn how the operating system shares a CPU between threads, and what goes wrong when threads share data. This unit also covers the concurrency half of boot.dev's Learn Golang course. Do the [C refresher](#c-refresher-before-u16) first, because the units from here to U21 use a little C.

<details>
<summary><strong>Lesson plan:</strong> 11 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Process states and Java threads | Ready, running and blocked, how a timer interrupt preempts `while (true)`; creating and starting Java threads (`start` vs `run`), `join`, `sleep`, interruption, Java's thread states mapped onto the OS's |
| 2 | Context switches | Saving registers and the kernel stack, the direct cost vs the indirect cost (cold caches, TLB misses), threads vs processes revisited (a switch between two threads of one process keeps the address space), why thousands of platform threads hurt, the `cs` column of `vmstat` |
| 3 | Executors and `CompletableFuture` | Thread pools and `ExecutorService`, `Future`, `invokeAll`, shutting down cleanly, `CompletableFuture` basics (`supplyAsync`, `thenApply`, `thenCombine`, `join`, `exceptionally`) |
| 4 | Virtual threads | Many virtual threads on a few carrier threads, why they suit blocking I/O, `Executors.newVirtualThreadPerTaskExecutor`, never pooling them; pinning comes in U36 |
| C1 | **Build checkpoint** (60 min) | Run the log analyzer over 1,000 generated log files: sequentially, on a fixed thread pool, then on virtual threads, each task returning its own counts to merge; the speed-up against your prediction |
| 5 | Scheduling metrics and policies | Turnaround vs response time, FIFO's convoy effect, shortest job first needing the future, round-robin and the time slice; scheduling a 3-process workload by hand |
| 6 | Real schedulers | The multi-level feedback queue and its priority boost, gaming it and the fix, Linux CFS (`vruntime` in a red-black tree) and its successor EEVDF, `nice`; the same workload under MLFQ |
| 7 | Race conditions | `counter++` as load, add and store (`javap` shows it), the interleaving that loses an update (**prove it**), critical sections, check-then-act and read-modify-write; a malicious-scheduler trace |
| 8 | Atomics and locks | Why disabling interrupts fails on many cores, cache coherence (MESI intuition), compare-and-swap and a spinlock built on it, `synchronized`, `AtomicInteger`'s CAS loop, `LongAdder`'s striping |
| C2 | **Build checkpoint** (60 min) | Reproduce the lost update with two threads and `counter++`, fix it three ways (`synchronized`, `AtomicInteger`, `LongAdder`) with your own tests, and benchmark them roughly against your prediction |
| 9 | Spinning vs blocking | When spinning wastes CPU and when sleeping costs too much, Linux futexes (fast in user space when uncontended), the JVM spinning before it parks; `ConcurrentHashMap`, and why compound actions still need atomicity. **Bug hunt**: an `INCR` built from `get` and `put` |
| 10 | Condition variables and producer-consumer | `wait`/`notify` and `Condition`, why the wait sits in a `while` (spurious wakeups, Mesa semantics), a bounded buffer, mutex vs semaphore (`Semaphore`), `BlockingQueue` as the ready-made answer; a malicious-scheduler trace |
| 11 | Deadlock and priority inversion | The four Coffman conditions, lock ordering, `tryLock` with a timeout, reading a deadlock in a thread dump (`jstack`), priority inversion and priority inheritance (the Mars Pathfinder bug); a malicious-scheduler trace |
| C3 | **Build checkpoint** (60 min) | Make the key-value store safe for several threads: the expiry sweep moves to a background thread that shuts down cleanly, and your own test shows `INCR` losing updates under contention, then passes after your fix; your notes explain why swapping in a `ConcurrentHashMap` alone would not fix it |

</div>

</details>

**Resources:** the [operating systems resources](#operating-systems-resources), plus [Dev.java: Virtual Threads](https://dev.java/learn/api/virtual-threads/).

**On Synapse**

- [Concurrency: the Basics](/synapse/programming-languages/java/advanced/concurrency-the-basics) (Java)
- [Concurrency: High-Level & Virtual Threads](/synapse/programming-languages/java/advanced/concurrency-high-level-and-virtual-threads) (Java)
- [Concurrency: Coordination](/synapse/programming-languages/java/advanced/concurrency-coordination) (Java)
- [Producer-Consumer](/synapse/low-level-design/multithreading-concurrency/producer-consumer) (Low Level Design)

**Build:** run your log analyzer over 1,000 log files at once with virtual threads and measure the speed-up. Then make your key-value store safe for several threads.

**Done when:** you can explain a race condition and how to fix it.

### U17 Virtual memory, allocators and containers

★ Expert unit. You learn how each process gets its own private view of memory, and why a container is just a process with limits. The builds need Linux: use the virtual machine or container from U02.

<details>
<summary><strong>Lesson plan:</strong> 8 lessons and 2 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Why virtual memory | Isolation, the illusion of one big contiguous memory, page size, splitting an address into a virtual page number and an offset; translating addresses by hand in a toy system (16-bit addresses, 256-byte pages) |
| 2 | Page tables | Why a flat page table explodes for 64-bit addresses, multi-level page tables (4 levels on x86-64), sparse address spaces, `CR3`, walking one translation step by step |
| 3 | The TLB | Caching translations, hit and miss costs, effective access time, context switches that flush entries or tag them (ASID, PCID), huge pages and TLB reach |
| 4 | Page faults, copy-on-write and mapped files | The trap on Valid = 0: minor faults, major faults and segmentation faults; demand paging; why `fork` is instant with copy-on-write; memory-mapped files with `mmap` and Java's `FileChannel.map` |
| C1 | **Build checkpoint** (60 min) | Inspect `/proc/<pid>/maps` and `status` for a running Java process: find the heap, thread stacks, the code cache and mapped files, count its minor and major page faults, then map a file with `FileChannel.map` and watch the mappings change; checked with commands, with your answers in your notes |
| 5 | Page replacement and thrashing | Belady's optimal, LRU, the clock algorithm, working sets, thrashing, swap, and the Linux OOM killer (`oom_score`) |
| 6 | Memory allocators | `brk`/`sbrk` vs `mmap`, free lists, splitting and coalescing, internal vs external fragmentation (a sequence of `malloc` and `free` on a 1 KB heap), the buddy allocator for pages and SLUB for kernel objects; how the JVM reserves its heap and allocates by bumping a pointer |
| 7 | Inter-process communication | Pipes (a kernel ring buffer), shared memory (the fastest, but you synchronize), Unix domain sockets, signals (`SIGTERM` vs `SIGKILL`, and the JVM's shutdown hooks). **Compare** |
| 8 | Containers demystified | A container is a process: namespaces (PID, network, mount, UTS, user), cgroups v2 (CPU quota and throttling, `memory.max` and the OOM kill), OverlayFS layers; what a JVM's memory is made of (heap, metaspace, thread stacks, code cache, direct buffers) and why a container is OOM-killed while the host has free RAM (**prove it**). **Bug hunt**: the OOM-killed Java container |
| C2 | **Build checkpoint** (60 min) | Run `unshare --pid --fork --mount-proc bash` and explain what `ps` and `/proc` show; run a Java program under a cgroup memory limit and tell an OOM kill from a Java `OutOfMemoryError` by their symptoms; checked with commands, with your answers in your notes |

</div>

</details>

**Resources:** the [operating systems resources](#operating-systems-resources).

**Build:** find the heap, the thread stacks and the mapped files of a running Java process. Then run a Java program under a memory limit, and tell an OOM kill (the system stopping a process that uses too much memory) from a Java `OutOfMemoryError`.

### U18 File systems and async I/O

★ Expert unit. You learn what really happens when you save a file, what a crash can lose, and how one thread can serve thousands of connections.

<details>
<summary><strong>Lesson plan:</strong> 6 lessons and 2 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Disks and SSDs | Blocks and sectors, a hard disk's seek and rotation vs an SSD's pages, erase blocks and flash translation layer, sequential vs random I/O, latency numbers, why appending to a log is fast |
| 2 | File system layout | Superblock, bitmaps, inodes and data blocks, direct and indirect pointers vs ext4's extents, directories mapping names to inode numbers, tracing `open("/home/app/data.txt")` and counting its disk reads, hard vs symbolic links, file descriptors and the open-file table |
| 3 | The page cache and durability | Why `write()` returns before the data is on disk, dirty pages and writeback, `fsync` and `fdatasync`, Java's `FileChannel.force`, `O_DIRECT`, atomic replacement with `rename` plus an `fsync` of the directory; what `kill -9` can lose vs what a power cut can lose (**prove it**). **Bug hunt**: a "durable" write that only flushes a `BufferedWriter` |
| 4 | Crash consistency and journaling | What creating one file updates (bitmap, inode, directory, data), the inconsistent states a crash can leave, `fsck` vs journaling, data vs metadata journaling (ext4's ordered mode), write-ahead logging, torn writes and checksums (**prove it**) |
| C1 | **Build checkpoint** (60 min) | Give the key-value store an append-only log: append every write command, replay the log on startup, and skip a torn last record after a crash (simulated by cutting the file with `truncate`), with your own tests |
| 5 | I/O models and `epoll` | Blocking vs non-blocking I/O, thread-per-connection and the C10K problem, `select` and `poll` scanning in O(N), `epoll`'s interest set and ready list, edge vs level triggering, Java NIO's `Selector` on top of `epoll` |
| 6 | `io_uring` | Shared submission and completion rings, batching many operations per system call, SQPOLL, `epoll` vs `io_uring` for a high-throughput proxy; where Java stands (virtual threads over blocking I/O). **Compare** |
| C2 | **Build checkpoint** (60 min) | Measure the store's write throughput with `FileChannel.force` after every write, once a second and never, against your prediction; then a recap of the operating systems units (`strace ls`, `/proc/<pid>/maps` and `fd`, `unshare`), plus `strace -f` on a small NIO echo server (an AI agent can write it) to find `epoll_wait`; answers in your notes |

</div>

</details>

**Resources:** the [operating systems resources](#operating-systems-resources), plus [Redis persistence](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/).

**Build:** an append-only log for your key-value store that survives a crash, then a measurement of what each flushing policy costs.

### U19 Network foundations and TCP

You follow a packet from one machine to another, then learn how TCP turns unreliable packets into a reliable stream of bytes.

<details>
<summary><strong>Lesson plan:</strong> 8 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Layers and encapsulation | The TCP/IP model's four layers, headers wrapped on the way down and unwrapped on the way up, the MTU; the mini network used all unit: host A, a switch, a router, host B, with exact IP and MAC addresses |
| 2 | Ethernet and switches | MAC addresses, the Ethernet frame, how a switch learns its MAC table and floods unknown destinations, broadcast domains |
| 3 | IP addressing and routing | The IPv4 header's key fields (TTL, protocol), CIDR math (`/24` vs `/26`), private ranges, routing tables and longest-prefix match, the default gateway; IPv6: 128-bit addresses, SLAAC, NDP instead of ARP |
| 4 | ARP and the packet walk | ARP requests and replies, the ARP cache, which addresses change at each hop (the MACs do, the IPs don't: **prove it**); the packet-walk quiz from A to B |
| C1 | **Build checkpoint** (45 min) | Capture your own traffic with `tcpdump` or Wireshark: ping your gateway, label the ARP and ICMP packets and their Ethernet and IP headers, and check your subnet math against `ip addr` and `ip route`; answers in your notes |
| 5 | Ports, sockets and UDP | Ports and the 4-tuple, UDP datagrams and where UDP wins (DNS, media, QUIC), the socket lifecycle (`socket`, `bind`, `listen`, `accept`, `connect`) in C from Beej's guide and what Java's `ServerSocket` and `Socket` wrap; exercise (uses the C refresher): an echo server in C and in Java, compared under `strace -f -e trace=network`. **Compare**: UDP vs TCP |
| 6 | TCP's handshake and reliability | The 3-way handshake, initial sequence numbers, `SEQ` and `ACK` arithmetic (client ISN 1000, server ISN 5000, 500-byte segments), retransmission, the TCP state machine; TCP carries a byte stream, not messages. **Bug hunt**: a server that assumes one `read` is one command |
| C2 | **Build checkpoint** (60 min) | Serve the key-value store over TCP: a `ServerSocket`, one virtual thread per connection, one command per line (newline framing); talk to it with `nc`, with your own tests through a client socket |
| 7 | Flow control | Receive buffers, the advertised window (`rwnd`), the sliding window, a zero window and window probes; a slow receiver pushing back on a fast sender, and what a Java server that stops reading causes |
| 8 | Teardown and `TIME_WAIT` | The 4-way `FIN`/`ACK` close, half-closed connections (`shutdownOutput`), when `RST` is sent, why `TIME_WAIT` lasts 2 MSL (old duplicates, the last `ACK`) and what breaks without it, ephemeral-port exhaustion under connection churn |
| C3 | **Build checkpoint** (45 min) | Capture a session with your store using `tcpdump` and label every `SYN`, `SEQ`, `ACK` and `FIN`, predicting each number first; the stretch goal: speak RESP, so that `redis-cli` can connect |

</div>

</details>

**Resources:** the [networking resources](#networking-resources).

**Build:** serve your key-value store over TCP, then capture a session with `tcpdump` and label every packet.

### U20 Congestion control, NAT, DNS and HTTP clients

You learn how TCP avoids flooding the network and how names become addresses. Then you call real web APIs from Java.

<details>
<summary><strong>Lesson plan:</strong> 9 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Congestion control vs flow control | Protecting the network vs protecting the receiver, the congestion window, the effective window `min(rwnd, cwnd)`, slow start and `ssthresh`, why Linux starts at 10 segments (RFC 6928) |
| 2 | Loss recovery and modern algorithms | Additive increase and multiplicative decrease; a timeout vs three duplicate ACKs, fast retransmit and fast recovery; an RTT-by-RTT simulation from `cwnd` = 1 MSS with `ssthresh` = 16; CUBIC vs BBR |
| 3 | NAT and DHCP | Private address ranges, port translation tables, why NAT breaks inbound and peer-to-peer connections, STUN and TURN; how DHCP gives a laptop its address, gateway and DNS server |
| 4 | DNS | Recursive resolvers vs authoritative servers, root → TLD → authoritative, A, AAAA, CNAME, NS, MX and TXT records, TTLs and negative caching, UDP with a TCP fallback and DNS over HTTPS, the JVM's DNS cache; a cold-cache lookup of `api.example.com`, hop by hop (**prove it**) |
| C1 | **Build checkpoint** (45 min) | `dig +trace` on a real domain, annotated hop by hop, and a Wireshark capture of a DNS query and its response with each field labelled; answers in your notes |
| 5 | HTTP from the wire up | The anatomy of a URL, request and response messages, methods (safe and idempotent), status-code classes, headers, content types, keep-alive; reading it all with `curl -v`; API clients such as HTTPie or Bruno |
| 6 | HTTP semantics that bite | Idempotency and retries, caching headers (`Cache-Control`, `ETag`, conditional requests and 304), cookies and their attributes (`HttpOnly`, `Secure`, `SameSite`), CORS and preflight requests (enforced by the browser, not the server) |
| 7 | Java's `HttpClient` | Building requests, `send` vs `sendAsync` with `CompletableFuture`, connect and request timeouts, redirects, HTTP/2, body handlers. **Compare**: synchronous vs asynchronous; **Bug hunt**: the client with no timeout |
| C2 | **Build checkpoint** (60 min) | An HTTP client that fetches one page of a public paginated JSON API, with timeouts and clear handling of 4xx and 5xx responses, tested with your own tests against a local stub server |
| 8 | JSON and Jackson | JSON's types, mapping to records with Jackson, ignoring unknown fields, naming strategies, dates, `null` vs a missing field |
| 9 | Calling REST APIs robustly | Pagination (offsets, cursors and link headers), API keys and bearer tokens, 4xx vs 5xx, retries with exponential backoff and jitter for idempotent requests only, `429` and `Retry-After` |
| C3 | **Build checkpoint** (60 min) | Follow every page into records, retrying 429 and 503 with backoff and jitter, with your own tests against a stub that fails on purpose |

</div>

</details>

**Resources**

- **Primary:** MDN: [Overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview), [HTTP messages](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Messages), [Status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status), [Caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching), [CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS), [Cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies).
- [OpenJDK: Introduction to the Java HTTP Client](https://openjdk.org/groups/net/httpclient/intro.html)
- [Baeldung: Java HttpClient guide](https://www.baeldung.com/java-9-http-client) and [Jackson tutorials](https://www.baeldung.com/jackson) (many of them use Jackson 2)
- Jackson 3 is the default since Spring Boot 4. Its packages moved from `com.fasterxml.jackson` to `tools.jackson`, and you build a mapper with `JsonMapper.builder()`. Annotations such as `@JsonProperty` kept their old package, but `@JsonSerialize` and the other databind ones moved. See the [migration guide](https://github.com/FasterXML/jackson/blob/main/jackson3/MIGRATING_TO_JACKSON_3.md) and Spring's [introduction to Jackson 3](https://spring.io/blog/2025/10/07/introducing-jackson-3-support-in-spring/).
- For Lessons 1 to 4, the [networking resources](#networking-resources).

**On Synapse**

- [Networking Essentials](/synapse/system-design-from-first-principles/foundations/networking-essentials) (System Design)

**Build:** an HTTP client that follows every page of a public JSON API, and retries safely when the server is busy.

**Done when:** you can call a paginated JSON API, map the results to records, and handle timeouts and 4xx/5xx errors cleanly.

### U21 HTTP/2, HTTP/3, TLS and gRPC, plus the Pokedex build

You learn how modern HTTP and encryption work on the wire. Then you build a command-line Pokedex with a cache.

<details>
<summary><strong>Lesson plan:</strong> 7 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | From HTTP/1.1 to HTTP/2 | One request at a time per connection, browsers' six parallel connections, HTTP/2's binary frames, streams multiplexed over one TCP connection, header compression, TCP head-of-line blocking |
| 2 | HTTP/3 and QUIC | QUIC over UDP, loss recovery per stream, TLS built in, 0-RTT resumption and its replay risk, connection IDs and migrating from Wi-Fi to 5G |
| 3 | TLS 1.3 | What TLS guarantees, an ECDHE key exchange followed by AES-GCM, the post-quantum hybrid key exchange (`X25519MLKEM768`, on by default in JDK 27) and the "record now, decrypt later" attack it answers, why payloads aren't encrypted with RSA, signatures (ECDSA) for authentication, forward secrecy, the 1-RTT handshake; round trips before the first byte for HTTP/1.1 over TLS 1.2 vs HTTP/3 over TLS 1.3 (**prove it**) |
| 4 | Certificates and mTLS | Certificate chains and certificate authorities, hostname verification, Java's truststore (`keytool`, `cacerts`), "PKIX path building failed", mutual TLS for service-to-service authentication |
| C1 | **Build checkpoint** (45 min) | `curl -v --http3` against a site that supports HTTP/3, `openssl s_client -showcerts` to walk a certificate chain, and a Wireshark capture of a TLS 1.3 handshake with each message labelled; round-trip counts against your prediction, in your notes |
| 5 | Real-time and RPC protocols | REST with JSON vs gRPC with Protobuf over HTTP/2 vs server-sent events vs WebSockets; justifying a choice for internal services, live chat and AI token streaming. **Compare** |
| 6 | The Pokedex design | A REPL with a command registry (as in your key-value store), the commands `help`, `exit`, `map`, `mapb`, `explore`, `catch`, `inspect` and `pokedex`, following the PokeAPI's `next` and `previous` links, mapping its JSON to records |
| C2 | **Build checkpoint** (60 min) | Pokedex v1: the REPL with `help`, `exit`, `map`, `mapb` and `explore` against the PokeAPI, with your own tests against a stub server |
| 7 | A cache with expiry | A `ConcurrentHashMap` of values with their creation times, read-through, expiry on read plus a scheduled cleanup, testing with a fake `Clock`, the race between the cleanup and readers. **Bug hunt**: check-then-act in the cache |
| C3 | **Build checkpoint** (60 min) | Add the expiring cache, then `catch`, `inspect` and `pokedex`; repeated requests come from the cache, shown by your own tests and by timing |

</div>

</details>

**Resources:** the [PokéAPI documentation](https://pokeapi.co/v2/), the resources of [U20](#u20-congestion-control-nat-dns-and-http-clients), and the [networking resources](#networking-resources).

**Build:** the boot.dev Pokedex in Java, where repeated requests come from the cache instead of the network.

[↑ Back to the path at a glance](#the-path-at-a-glance)

---

## Stage 4: Databases (U22-U25)

You learn to design tables, write SQL, and understand why one query is fast and another is slow. PostgreSQL is the database throughout.

### U22 Relational model and core SQL

You learn how to split data into tables, and how to ask questions of it.

<details>
<summary><strong>Lesson plan:</strong> 8 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | The relational model | Tables, rows and columns, PostgreSQL types (`bigint`, `text`, `numeric` for money, `timestamptz`, `boolean`, `uuid`), primary keys (natural vs surrogate), foreign keys, constraints (`NOT NULL`, `UNIQUE`, `CHECK`, foreign-key actions), relational algebra in one picture; running PostgreSQL and `psql` |
| 2 | CRUD and basic queries | `INSERT` (several rows, `RETURNING`), `SELECT` with `WHERE` (`AND`/`OR` precedence, `IN`, `BETWEEN`, `LIKE`), `ORDER BY` with `NULLS FIRST` or `LAST`, `LIMIT` and `OFFSET`, `DISTINCT`, `UPDATE` and `DELETE` (and the forgotten `WHERE`) |
| 3 | Aggregation and execution order | `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`, the rules of `GROUP BY`, `HAVING` vs `WHERE`, the logical execution order (`FROM` → `JOIN` → `WHERE` → `GROUP BY` → `HAVING` → `SELECT` → `DISTINCT` → `ORDER BY` → `LIMIT`) and why an alias fails in `WHERE` |
| C1 | **Build checkpoint** (60 min) | On a seeded e-commerce database (`users`, `orders`, `order_items`), 10 queries (CRUD, filtering, sorting, aggregation), each checked against the spec's expected rows |
| 4 | Joins | Inner, left, right, full outer, cross and self joins, join conditions vs filters, a right-table filter in `WHERE` vs in a `LEFT JOIN`'s `ON` (predict the rows), many-to-many through a join table. **Bug hunt**: a join that multiplies rows and inflates a `SUM` |
| 5 | `NULL` and subqueries | Three-valued logic, `= NULL` vs `IS NULL`, scalar, `IN`, `EXISTS` and correlated subqueries, why `NOT IN (subquery)` returns no rows when the subquery holds one `NULL` (**prove it**), `COUNT(*)` vs `COUNT(col)`, `COALESCE`. **Compare**: `NOT IN` vs `NOT EXISTS` vs `LEFT JOIN … IS NULL` |
| 6 | Normalization I | Update, insert and delete anomalies, functional dependencies, 1NF, 2NF and 3NF, stepping a messy spreadsheet table through each |
| C2 | **Build checkpoint** (60 min) | 10 more queries on the same database: every kind of join, `NULL` traps and subqueries, each checked against the spec's expected rows |
| 7 | Normalization II and modeling | BCNF, deliberate denormalization (read speed, history such as the price at the time of an order), one-to-one, one-to-many and many-to-many relationships, naming conventions, ER diagrams |
| 8 | Indexes: a first look | An index as a sorted structure that finds rows without reading the whole table, `CREATE INDEX`, `EXPLAIN` (`Seq Scan` vs `Index Scan`), selectivity, the cost of indexes on writes, indexing foreign keys; the depth comes in U24 and U25 |
| C3 | **Build checkpoint** (60 min) | Design the blog schema (users, posts, comments, tags) normalized to 3NF, with keys, constraints and indexes on foreign keys; the spec gives the requirements and the queries the schema must support, and the design is yours |

</div>

</details>

**Resources**

- **Primary:** [boot.dev Learn SQL](https://www.boot.dev/courses/learn-sql): about 30 hours across 97 lessons, from tables to performance.
- [SQLBolt](https://sqlbolt.com/): quick interactive lessons, good for review.
- [PostgreSQL tutorial](https://www.postgresql.org/docs/current/tutorial.html): official. PostgreSQL 19, released on 19 Nov 2026, is the current version.
- [Use The Index, Luke](https://use-the-index-luke.com/): free book on indexing, written for developers.

**On Synapse**

- [SQL: the book's overview](/synapse/programming-languages/sql/index) (SQL)
- [Data Definition](/synapse/programming-languages/sql/foundations/data-definition) (SQL)
- [GROUP BY and HAVING](/synapse/programming-languages/sql/aggregation/group-by-and-having) (SQL)
- [Joins](/synapse/programming-languages/sql/multiple-tables/joins) (SQL)
- [Keys and References](/synapse/programming-languages/sql/schema-and-constraints/keys-and-references) (SQL)
- [Normalisation](/synapse/programming-languages/sql/schema-and-constraints/normalisation) (SQL)

**Build:** 20 queries on an e-commerce database, then a blog schema of your own design (users, posts, comments, tags).

### U23 Analytical SQL

You learn window functions, recursive queries and set operations. Then you run SQL from Java with JDBC, and see what happens when two transactions touch the same row.

<details>
<summary><strong>Lesson plan:</strong> 7 lessons and 2 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Window functions vs `GROUP BY` | `OVER`, `PARTITION BY` and `ORDER BY` inside a window, keeping rows instead of collapsing them, `ROW_NUMBER`, `RANK` and `DENSE_RANK` on tied values (**prove it**), running totals |
| 2 | Offsets and frames | `LAG` and `LEAD` (day-over-day growth, retention), frame clauses (`ROWS BETWEEN 6 PRECEDING AND CURRENT ROW` vs `RANGE`), the default frame's surprise with ties, a 7-day moving average, filling missing dates with `generate_series` |
| 3 | CTEs and recursive CTEs | `WITH` for readable queries, how PostgreSQL inlines or materializes them, recursive CTEs (anchor, recursive term, termination), an org chart and a category tree, guarding against cycles |
| C1 | **Build checkpoint** (60 min) | Queries 1-10 of 20 on the blog schema with seeded data: window functions, frames and a recursive CTE, each checked against the spec's expected rows (ties, missing dates and `NULL`s included) |
| 4 | Subqueries and set operations | Correlated vs uncorrelated, `EXISTS` vs `IN`, `UNION` vs `UNION ALL` (the cost of removing duplicates), `INTERSECT` and `EXCEPT`, top-N per group, gaps and islands. **Compare**: a window function vs a self-join vs a correlated subquery |
| 5 | JDBC | `DataSource` and `Connection`, `PreparedStatement` and why it prevents SQL injection, `ResultSet` and type mapping (`getLong`, `getObject` with `java.time` types), try-with-resources for all three, mapping rows to records. **Bug hunt**: a query built by string concatenation |
| 6 | Transactions and connection pools | ACID, autocommit, `commit` and `rollback` from Java (a money transfer), a first look at isolation (the next lesson), why PostgreSQL connections are expensive, HikariCP (pool size, timeouts, leak detection) |
| 7 | Isolation levels and row locks | Two `psql` sessions side by side: PostgreSQL's default, read committed, and the lost update it allows; repeatable read and serializable, the anomalies each prevents and the retry a serialization failure needs; row locks with `SELECT … FOR UPDATE`, one session waiting for another, and two sessions deadlocking; booking one seat safely three ways (a unique constraint, `FOR UPDATE`, a conditional `UPDATE`). The depth (write skew, MVCC, SSI) comes in U38 |
| C2 | **Build checkpoint** (60 min) | Queries 11-20 (set operations, top-N per group, gaps and islands), then five of the 20 run from Java with `PreparedStatement` through HikariCP, with your own tests against the database |

</div>

</details>

**Resources:** those of [U22](#u22-relational-model-and-core-sql), plus:

- [Oracle: JDBC Basics](https://docs.oracle.com/javase/tutorial/jdbc/basics/index.html). It was written for JDK 8, but the core JDBC API is unchanged.
- PostgreSQL: [Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html) and [Explicit Locking](https://www.postgresql.org/docs/current/explicit-locking.html). They show what each level prevents, and how row locks behave.

**On Synapse**

- [Window Basics](/synapse/programming-languages/sql/window-functions/window-basics) (SQL)
- [Non-recursive CTEs](/synapse/programming-languages/sql/ctes-and-recursion/non-recursive-ctes) (SQL)
- [ACID and Transactions](/synapse/programming-languages/sql/transactions-and-concurrency/acid-and-transactions) (SQL)
- [Isolation Levels](/synapse/programming-languages/sql/transactions-and-concurrency/isolation-levels) (SQL)

**Build:** 20 queries on your blog schema, including joins and window functions. Then run some of them from Java with `PreparedStatement`.

**Done when:** you can design a normalized schema, explain why a query is slow from its plan, and add the right index.

### U24 Storage engines and indexing

★ Expert unit. You build an RSS blog aggregator, a program that collects posts from many blogs. Along the way, you learn how a database stores rows and indexes on disk.

<details>
<summary><strong>Lesson plan:</strong> 10 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Migrations with Flyway | Versioned migrations (`V1__init.sql`), checksums and why an applied migration is never edited, repeatable migrations, running them at startup and in tests; the aggregator's users, feeds, follows and posts (the requirements come from the spec, the schema is yours) |
| 2 | Three levels of data access | Plain JDBC vs Spring's `JdbcClient` (used as a library, before Spring Boot) vs jOOQ's type-safe DSL with code generation, and what each costs and buys. **Compare** |
| 3 | Feeds and idempotent ingestion | RSS and Atom structure, parsing with ROME, GUIDs and dates, malformed feeds, de-duplicating posts with a unique constraint and `INSERT … ON CONFLICT DO NOTHING` |
| C1 | **Build checkpoint** (60 min) | Aggregator v1: Flyway migrations, CLI commands for users, feeds and follows, and ingesting one feed from a file without duplicates, with your own tests against PostgreSQL |
| 4 | Scheduled and concurrent fetching | `ScheduledExecutorService` (fixed rate vs fixed delay), fetching feeds concurrently with virtual threads and `HttpClient`, timeouts, one broken feed not stopping the others, conditional requests (`ETag`, `If-Modified-Since`), the browse command |
| 5 | Pages and heap files | Why databases read fixed-size pages (8 KB in PostgreSQL, 16 KB in InnoDB), the slotted page (header, line pointers, tuples), heap files and tuple IDs (`ctid`), TOAST for big values |
| 6 | Buffer pools | The buffer pool manager (pinning, dirty pages, eviction with LRU-K or the clock), PostgreSQL's `shared_buffers` and its clock sweep, double buffering with the OS page cache, the hits and reads in `EXPLAIN (ANALYZE, BUFFERS)` |
| C2 | **Build checkpoint** (60 min) | Scheduled, concurrent fetching of real feeds with timeouts and isolated failures, and the browse command; then run the browse query twice with `EXPLAIN (ANALYZE, BUFFERS)` and explain the shared hits and reads |
| 7 | B+ trees | Internal vs leaf pages, a fan-out in the hundreds and 3-4 page reads for 100 million rows, search, insert and page splits, range scans along the leaves, random UUIDv4 keys vs sequential or UUIDv7 keys (page splits and write amplification; PostgreSQL 18 added `uuidv7()`) |
| 8 | Clustered vs heap storage | InnoDB's clustered primary key and the double lookup through a secondary index vs PostgreSQL's heap with indexes of tuple IDs, HOT updates, the visibility map and index-only scans |
| 9 | Composite indexes | Equality columns before range columns, the leftmost-prefix rule (**prove it**) and its exception, the skip scan (PostgreSQL 18: a query without the leading column can still use the index when that column has few distinct values), when an index also satisfies `ORDER BY`; five `WHERE` + `ORDER BY` queries against `(status, created_at, user_id)`: full use, partial use, a skip scan or a full scan. **Bug hunt**: a slow query whose index puts the range column first |
| 10 | Covering, partial, expression and GIN indexes | `INCLUDE` and index-only scans, selectivity and when the planner prefers a sequential scan, partial indexes, expression indexes (`LOWER(email)`), GIN for JSONB and full-text search |
| C3 | **Build checkpoint** (60 min) | Generate 1 million posts with `generate_series`, time four browse and filter queries before and after a composite index you design, explain each plan with the leftmost-prefix rule or a skip scan, then add one covering index and show an index-only scan |

</div>

</details>

**Resources**

- [Flyway documentation](https://documentation.red-gate.com/fd)
- [Spring Framework: Data Access with JDBC](https://docs.spring.io/spring-framework/reference/data-access/jdbc.html)
- [jOOQ](https://www.jooq.org/): type-safe SQL in Java, widely used in production.
- [ROME](https://github.com/rometools/rome): the standard Java library for RSS and Atom.
- [Use The Index, Luke](https://use-the-index-luke.com/)

**On Synapse**

- [B-Tree Indexes](/synapse/programming-languages/sql/indexes-and-performance/b-tree-indexes) (SQL)
- [Other Index Types](/synapse/programming-languages/sql/indexes-and-performance/other-index-types) (SQL)

**Build:** the boot.dev "Gator" aggregator in Java. Register users, add and follow feeds, fetch them on a schedule into PostgreSQL, and browse the latest posts.

### U25 Query execution, EXPLAIN ANALYZE and vector search

★ Expert unit. You learn to read query plans and fix slow queries. Then you add search by meaning, rather than by keywords, to your aggregator.

<details>
<summary><strong>Lesson plan:</strong> 9 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | The cost-based optimizer | Parse, rewrite, plan, execute; cost units; JIT compilation of queries, off by default since PostgreSQL 19; the statistics the planner uses (`reltuples`, `pg_stats`: distinct counts, histograms, most common values, correlation) and `ANALYZE`; when estimates go wrong: stale statistics, correlated columns (`city = 'Paris' AND country = 'France'`) and `CREATE STATISTICS`, a cardinality error cascading into the wrong join |
| 2 | Physical join algorithms | Nested loop and index nested loop, hash join (build, probe, spilling past `work_mem` × `hash_mem_multiplier`), merge join on sorted inputs, choosing by input sizes and indexes |
| 3 | Reading `EXPLAIN (ANALYZE, BUFFERS)` | Reading from the innermost node outward (**prove it**), startup vs total cost, actual time × loops, estimated vs actual rows, shared hits vs reads (shown by `EXPLAIN ANALYZE` on its own since PostgreSQL 18), scan types (sequential, index, index-only, bitmap), an in-memory quicksort vs an external merge sort on disk |
| 4 | Slow-query surgery | A non-sargable predicate (`LOWER(email)`) and its fixes, `OFFSET 500000` vs keyset pagination, a hash join spilling to disk, an application issuing N+1 queries (**try first**) |
| C1 | **Build checkpoint** (60 min) | Find and fix two slow queries in your aggregator with `EXPLAIN (ANALYZE, BUFFERS)`, with the plans before and after in your notes |
| 5 | Embeddings | Turning text into a fixed-length vector, nearby vectors as similar meaning, embedding queries and documents with the same model, running all-MiniLM-L6-v2 (384 dimensions) in process with LangChain4j |
| 6 | Distance and exact search | Cosine distance vs inner product vs Euclidean distance, normalized vectors, exact k-nearest neighbors as a full scan; pgvector: `CREATE EXTENSION vector`, a `vector(384)` column, the `<=>` operator |
| 7 | Approximate indexes | HNSW (a layered graph; `m`, `ef_construction` and `hnsw.ef_search`) vs IVFFlat (lists trained on your data; `ivfflat.probes`), build time and memory, why a graph search can miss a true nearest neighbor (**prove it**), the speed-versus-recall trade-off. **Compare** |
| C2 | **Build checkpoint** (60 min) | Embed every post in process, store the vectors in pgvector, and compare an exact scan with an HNSW index for speed, with your own tests |
| 8 | Measuring quality and filtering | Recall@k against exact results (recall@10 computed by hand first; **prove it**), why a `WHERE` filter on top of an approximate index can return fewer matches, and the fixes, hybrid search with PostgreSQL's full-text search; "semantic search misses obvious posts since we added a category filter". **Bug hunt** |
| 9 | Retrieval-augmented generation | Chunking, retrieving the top matches, assembling a prompt with its sources, citing them, evaluating answers, prompt injection hidden in retrieved text |
| C3 | **Build checkpoint** (60 min) | Measure HNSW's recall@10 against exact search over a set of queries while you vary `hnsw.ef_search`, and fix filtered search; the stretch goal: answer questions about recent posts with RAG |

</div>

</details>

**Resources**

- [pgvector](https://github.com/pgvector/pgvector): vector similarity search inside PostgreSQL.
- [LangChain4j: in-process embedding models](https://docs.langchain4j.dev/integrations/embedding-models/in-process): run a small model such as all-MiniLM-L6-v2 inside your Java process, with no API costs.
- [LangChain4j: RAG tutorial](https://docs.langchain4j.dev/tutorials/rag)

**On Synapse**

- [EXPLAIN and Query Plans](/synapse/programming-languages/sql/indexes-and-performance/explain-and-query-plans) (SQL)

**Build:** embed every post, store the vectors in pgvector, and compare an exact scan with an HNSW index for speed and recall@10. Optionally, answer questions about recent posts with retrieval-augmented generation (RAG), which sends the best matches to a language model as context.

[↑ Back to the path at a glance](#the-path-at-a-glance)

---

## Stage 5: Job-ready backend engineer (U26-U34)

This is the longest stage. You build one real API, secure it, cache it, split a service out of it and test it. Then you build a capstone and prepare for interviews.

Spring Boot is the center of the Java backend job market, so give U26 the most time.

### U26 Spring Boot APIs and clean architecture

You build a tiny web server by hand first, then see what Spring automates for you. This unit replaces boot.dev's Learn HTTP Servers course.

<details>
<summary><strong>Lesson plan:</strong> 13 lessons and 4 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | A server from first principles | The JDK's `HttpServer`: handlers, routing by path and method, reading a body, writing JSON with Jackson 3 (`tools.jackson`, an immutable `JsonMapper`; Spring Boot 4's default, while older code and tutorials show Jackson 2's `com.fasterxml` names), status codes and headers; what it leaves to you, and what Spring automates |
| 2 | Inversion of control and dependency injection | `new` inside a service and why it hurts, constructor injection by hand from one composition root, then Spring's container: `@Component` and `@Service`, `@Configuration` and `@Bean`, constructor vs field injection |
| 3 | Spring Boot essentials | Starters, auto-configuration at a glance (the depth comes in U27), `application.yml`, typed `@ConfigurationProperties`, profiles, Actuator's health and metrics endpoints; null-safety with JSpecify (`@NullMarked` packages, `@Nullable`), which Spring Framework 7 uses throughout |
| C1 | **Build checkpoint** (60 min) | Chirpy v0: a health check and chirp validation (a length limit, masked profanity), first with `HttpServer`, then as a Spring Boot app with typed configuration and Actuator, with your own tests |
| 4 | Spring MVC | `@RestController`, the mapping annotations, `@PathVariable`, `@RequestParam`, `@RequestBody` into records, `ResponseEntity` and status codes, a request's path through the `DispatcherServlet`. **Compare** with Lesson 1's `HttpServer` |
| 5 | Validation and errors | Jakarta Bean Validation (`@NotBlank`, `@Size`, `@Valid`, a custom constraint), `@ControllerAdvice` and `@ExceptionHandler`, Problem Details (RFC 9457), mapping domain exceptions to statuses, never leaking a stack trace. **Bug hunt**: the validation that never runs |
| 6 | Domain-driven design essentials | Entities vs value objects (`Money` and `Email` as validated records), aggregate roots as consistency boundaries, repositories as collection-like interfaces |
| 7 | Hexagonal architecture | Ports and adapters, dependencies pointing inward, keeping framework and JPA annotations out of the domain (and the mapping it costs), the package layout; a typical beginner's service mixing SQL, HTTP calls, `LocalDateTime.now()` and pricing rules, taken apart step by step |
| C2 | **Build checkpoint** (60 min) | Users and chirps with validation and Problem Details, the domain free of Spring behind ports, an in-memory adapter for now; your own `@WebMvcTest` tests and plain domain tests |
| 8 | Spring Data JPA I | Entities and mappings, ID strategies (identity, sequence, UUID), `JpaRepository`, derived queries and `@Query`, Flyway with Spring Boot, mapping domain objects to entities inside the persistence adapter |
| 9 | Spring Data JPA II | Relationships (`@ManyToOne`, `@OneToMany`, the owning side, `mappedBy`, cascades), `@Transactional` in the service layer, spotting the N+1 problem in the SQL log (the fixes come in U27), dropping down to `JdbcClient` for reports and bulk work. **Compare**: JPA vs `JdbcClient` |
| 10 | Testable seams and testing Spring | Injecting a `Clock` instead of calling `LocalDateTime.now()` (**prove it**), fakes vs mocks, test slices (`@WebMvcTest`, `@DataJpaTest`), `@SpringBootTest` with Testcontainers and `@ServiceConnection`, keeping the suite fast |
| C3 | **Build checkpoint** (60 min) | The JPA persistence adapter with Flyway, integration tests against PostgreSQL in Testcontainers, and a chirp's creation time from an injected `Clock`, tested with a fixed clock |
| 11 | Authentication basics | Hashing passwords with BCrypt (the why comes in U29), a login endpoint, JWT access tokens (structure, signing, expiry, validation), refresh tokens stored server-side with rotation and revocation, the `Authorization: Bearer` header; Spring Security comes in U29 |
| 12 | API design | Resource naming, methods and status codes, versioning, offset vs cursor pagination, idempotency, receiving webhooks (an API-key check, idempotent handling), OpenAPI documentation, an admin metrics endpoint |
| 13 | Calling other services | `RestClient` and HTTP service interfaces (`@HttpExchange`), with `RestTemplate` deprecated since Spring Framework 7; connect and read timeouts, mapping error statuses to your own exceptions, Spring's built-in `@Retryable` and `@ConcurrencyLimit` (`@EnableResilientMethods`) and which calls are safe to retry, testing against a stub server. **Bug hunt**: the retried `POST` that ran twice |
| C4 | **Build checkpoint** (60 min) | Login with JWT access and refresh tokens (and revocation), only a chirp's owner may delete it, a webhook that upgrades users, an admin metrics endpoint, cursor pagination and OpenAPI docs, with your own tests in Testcontainers |

</div>

</details>

**Resources**

- **Primary:** [Spring guide: Building REST services with Spring](https://spring.io/guides/tutorials/rest), then the [Spring Boot reference](https://docs.spring.io/spring-boot/index.html) (4.2 is the current release).
- [Spring Start Here (Manning)](https://www.manning.com/books/spring-start-here): the clearest beginner book on Spring fundamentals. This page is the 2021 first edition; Manning also lists a second edition.
- [Spring Data JPA reference](https://docs.spring.io/spring-data/jpa/reference/) and [Vlad Mihalcea's Hibernate tutorials](https://vladmihalcea.com/tutorials/hibernate/), the best source on JPA performance.
- Spring Framework reference: [REST clients](https://docs.spring.io/spring-framework/reference/integration/rest-clients.html), [Resilience features](https://docs.spring.io/spring-framework/reference/core/resilience.html) and [Null-safety](https://docs.spring.io/spring-framework/reference/core/null-safety.html).
- [Testcontainers: Getting started in a Spring Boot project](https://testcontainers.com/guides/testing-spring-boot-rest-api-using-testcontainers/)

**On Synapse**

- [Dependency Injection & Error Handling](/synapse/low-level-design/best-practices/dependency-injection-and-error-handling) (Low Level Design)
- [API & Database Design](/synapse/low-level-design/best-practices/apis-db-design) (Low Level Design)
- [Authentication & Authorization](/synapse/system-design-from-first-principles/production-engineering/authn-authz) (System Design)
- [API Design](/synapse/system-design-from-first-principles/foundations/api-design) (System Design)

**Build:** a social-posting API like boot.dev's "Chirpy". Include users, posts, login with JWT and refresh tokens, a webhook endpoint and an admin metrics endpoint. Test it against a real PostgreSQL in Testcontainers. This API grows through U27 to U30 and U32.

**Done when:** you can build a validated, documented, tested CRUD API with auth in a day, without a tutorial.

### U27 Spring and Hibernate under the hood

★ Expert unit. You learn how Spring and Hibernate work inside: proxies, transactions and the persistence context. It comes before the capstone because interviews at every level test it.

<details>
<summary><strong>Lesson plan:</strong> 9 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Reflection and annotations | `Class` objects, reading fields, methods and constructors, invoking a method reflectively, annotations kept at run time and read through reflection, the cost and the module system's limits (`setAccessible`) |
| 2 | Dynamic proxies | `java.lang.reflect.Proxy` and `InvocationHandler` (interfaces only) vs CGLIB subclass proxies (classes; `final` methods can't be intercepted), the call path through a proxy, a hand-written "transaction" proxy |
| 3 | The Spring container | Component scanning, bean definitions, constructor resolution, the bean lifecycle (instantiate, inject, `@PostConstruct`, post-processors wrapping proxies, destroy), singleton, prototype and request scopes and a short-lived bean injected into a singleton, auto-configuration backing off through `@Conditional`, the conditions report |
| C1 | **Build checkpoint** (60 min) | A 100-line dependency-injection container: scan annotated classes, inject through constructors, keep singletons, and wrap `@FakeTransactional` methods in a dynamic proxy that begins, commits or rolls back; your own tests, including what self-invocation does |
| 4 | `@Transactional` internals | The transaction interceptor inside the proxy, the transaction manager and the connection bound to the thread, self-invocation running with no transaction (**prove it**), private and `final` methods, `REQUIRED` vs `REQUIRES_NEW` (an audit log that survives a rollback), rollback only on unchecked exceptions by default, `readOnly` |
| 5 | The persistence context | Entity states (transient, managed, detached, removed), the first-level cache and identity, dirty checking (an `UPDATE` with no `save` call: predict the SQL), when Hibernate flushes, why a transaction holding thousands of managed entities slows down |
| 6 | Lazy loading | Lazy vs eager defaults (`@ManyToOne` is eager), proxies for lazy associations, `LazyInitializationException`, Open Session in View and why it hides N+1 queries |
| 7 | The N+1 problem | Counting queries in the SQL log and asserting the count in a test, three fixes: `JOIN FETCH` (and its in-memory pagination trap), `@EntityGraph` and batch fetching; DTO projections. **Compare** |
| C2 | **Build checkpoint** (60 min) | With SQL logging on, reproduce and fix three bugs in your U26 API, each shown by your own failing test first: a self-invocation that skips `@Transactional`, an N+1 query on a listing endpoint, and a `LazyInitializationException` once Open Session in View is off |
| 8 | Optimistic locking | A lost update between two concurrent requests, `@Version` and `OptimisticLockException`, answering 409 Conflict or retrying, pessimistic locking with `@Lock` for comparison |
| 9 | Spring MVC on virtual threads vs WebFlux | Thread-per-request, `spring.threads.virtual.enabled`, blocking JDBC on virtual threads and pools becoming the limit, WebFlux's event loop and backpressure, why blocking JDBC inside WebFlux defeats it; check: four rapid-fire production bugs, each named by its root cause (**try first**) |
| C3 | **Build checkpoint** (60 min) | Reproduce the lost update with your own concurrent test, fix it with `@Version` and a 409 Problem Details response, and write the root cause of all four bugs in your notes |

</div>

</details>

**Resources**

- **Primary:** Spring Framework reference: [Proxying mechanisms](https://docs.spring.io/spring-framework/reference/core/aop/proxying.html), [Using @Transactional](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html) and [Transaction propagation](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/tx-propagation.html).
- [Spring Boot: Creating your own auto-configuration](https://docs.spring.io/spring-boot/reference/features/developing-auto-configuration.html): reading it is the fastest way to see how auto-configuration backs off.
- [Dev.java: The Reflection API](https://dev.java/learn/api/reflection-method-handles/reflection/): ends by building a simple annotation-based interceptor and a dependency-injection framework. Plus [`java.lang.reflect.Proxy`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/reflect/Proxy.html).
- [A Short Guide to Hibernate 7](https://docs.hibernate.org/orm/current/introduction/html_single/Hibernate_Introduction.html): persistence contexts, proxies and lazy fetching, and fetching strategies.
- [High-Performance Java Persistence (Vlad Mihalcea)](https://vladmihalcea.com/books/high-performance-java-persistence/): the deepest book on JDBC, JPA and Hibernate performance.
- [Spring WebFlux reference](https://docs.spring.io/spring-framework/reference/web/webflux.html), so you can recognize reactive code in existing services.

**Build:** a 100-line dependency-injection container with reflection and a dynamic proxy. Then, in your API, reproduce and fix a self-invocation bug, an N+1 query, a `LazyInitializationException` and a lost update.

### U28 Storage, CDNs and Docker

You learn to store files in the cloud, serve them quickly from servers near the user, and package your API in a container.

<details>
<summary><strong>Lesson plan:</strong> 7 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Storage choices and S3 | Object vs file vs block storage vs database blobs, buckets and keys (prefixes, not folders), content types and metadata, public vs private buckets and Block Public Access, strong read-after-write consistency |
| 2 | Access and local testing | IAM users, roles and policies, least privilege, the AWS SDK's credentials chain, never long-lived keys in code, LocalStack and its Testcontainers module (since March 2026 its image needs a free account and a `LOCALSTACK_AUTH_TOKEN`, kept out of Git and passed to Compose, Testcontainers and CI) |
| 3 | Uploads and presigned URLs | The AWS SDK for Java v2 (`S3Client`), presigned PUT and GET URLs (expiry, a bound content type), the direct-upload sequence, multipart uploads for large files, checking an upload afterwards, designing keys |
| C1 | **Build checkpoint** (60 min) | Uploads in your API: an endpoint returns a presigned PUT URL from LocalStack, the client uploads directly, the API records the key and serves a presigned GET URL; your own tests with LocalStack in Testcontainers, its token read from the environment |
| 4 | CDNs and range requests | Edge caching and TTLs, `Cache-Control`, invalidation vs versioned URLs, origin access control for a private bucket, HTTP range requests and 206 Partial Content for video, signed URLs |
| 5 | Containers revisited | Containers vs virtual machines, namespaces, cgroups and OverlayFS again (**prove it**), images, layers and registries, `docker run` with ports, environment variables, volumes and networks, `logs` and `exec` |
| 6 | Dockerfiles for Java | Instructions (`FROM`, `COPY`, `RUN`, `ENTRYPOINT` vs `CMD`), layer caching and ordering, `.dockerignore`, multi-stage builds onto a slim JRE, Spring Boot's layered JARs, a non-root user, JVM memory in a container (`MaxRAMPercentage`); Jib and Buildpacks as alternatives. **Compare**; **Bug hunt**: the layer order that rebuilds everything |
| C2 | **Build checkpoint** (60 min) | Your Dockerfile for the API: multi-stage, layered, non-root, under 250 MB, with JVM memory set from the container limit; checked with `docker images` and a container run |
| 7 | Docker Compose and registries | Services, networks and named volumes, `depends_on` with health checks, `.env` files kept out of Git, profiles; tags vs digests and publishing to a registry |
| C3 | **Build checkpoint** (60 min) | `docker compose up` starts the API, PostgreSQL, Redis and LocalStack (its token from an uncommitted `.env` file) with health checks and a persistent database volume, uploads work end to end, and the image is published to a registry |

</div>

</details>

**Resources for storage and CDNs**

- **Primary:** [AWS SDK for Java 2.x developer guide](https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/home.html)
- [Amazon S3: presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html)
- [Amazon CloudFront developer guide](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Introduction.html)
- [Testcontainers: Testing AWS integrations with LocalStack](https://testcontainers.com/guides/testing-aws-service-integrations-using-localstack/). It was written before LocalStack required a token, so also read [LocalStack: Auth Token](https://docs.localstack.cloud/aws/getting-started/auth-token/). Set `LOCALSTACK_AUTH_TOKEN`, use a CI token in CI, and never commit either.

**Resources for Docker**

- **Primary:** [boot.dev Learn Docker](https://www.boot.dev/courses/learn-docker): about 18 hours across 43 lessons. Take it as it is, then add the Java specifics in this unit.
- [Docker: Get started](https://docs.docker.com/get-started/) and [Docker Compose docs](https://docs.docker.com/compose/)
- [Spring Boot: Container Images](https://docs.spring.io/spring-boot/reference/packaging/container-images/index.html): efficient images, Dockerfiles and Buildpacks.
- [Jib](https://github.com/GoogleContainerTools/jib): build Java images from Gradle or Maven without a Docker daemon.

**On Synapse**

- [Object Storage & Blobs](/synapse/system-design-from-first-principles/building-blocks/object-storage-and-blobs) (System Design)
- [CDN & Edge](/synapse/system-design-from-first-principles/building-blocks/cdn-and-edge) (System Design)

**Build:** add image or video uploads to your API using presigned URLs, tested locally with LocalStack. Serving them through real S3 and CloudFront is optional and costs money, so set an AWS billing alarm first.

**Done when:** `docker compose up` starts your API, PostgreSQL and Redis together, and your image is under 250 MB.

### U29 Web security

You learn how APIs get attacked, then you defend yours. This unit and U30 separate a junior who can build an API from one who can run it safely at scale.

<details>
<summary><strong>Lesson plan:</strong> 13 lessons and 5 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | The OWASP Top 10 | The 2025 edition's ten risks and how each shows up in a Java API, broken access control first; setting up the PortSwigger Web Security Academy |
| 2 | Injection and XSS | How SQL injection works, prepared statements and the places a parameter can't go (identifiers, `ORDER BY`: allowlists), reflected, stored and DOM XSS, output encoding by context, Content Security Policy, input validation as defense in depth |
| 3 | Crypto primitives and TLS | Hash vs MAC vs digital signature vs encryption, password hashing with BCrypt or Argon2 (salt, work factor, slow on purpose) instead of encryption or SHA-256 (**prove it**), JWT signing with HS256 vs RS256 or ES256, TLS 1.3 and mTLS revisited, never inventing your own scheme. **Compare**: hashing times |
| C1 | **Browser lab** (60 min) | The PortSwigger SQL injection and XSS labs (apprentice level), each recorded in your notes with the payload that worked and the fix |
| 4 | Spring Security | The filter chain and `SecurityFilterChain` configuration, authentication vs authorization, sessions vs JWTs for an API, password storage with `DelegatingPasswordEncoder`, passkeys (WebAuthn: a key pair per site instead of a shared secret, so nothing to phish or leak) and Spring Security's support for them, CSRF (when it applies), CORS |
| 5 | Authorization | Role-based checks, ownership checks against insecure direct object references, method security with `@PreAuthorize`, testing 401 and 403; the PortSwigger access-control labs. **Bug hunt**: an endpoint that trusts the ID in the URL |
| C2 | **Build checkpoint** (60 min) | Lock down your API with Spring Security: JWT validation as a resource server, ownership checks, method security, and your own tests for 401 and 403; then attack it with what you've learned and record each attempt |
| 6 | OAuth 2.0 and OpenID Connect | Client, resource server and authorization server, the authorization code grant with PKCE for browser and mobile apps (**prove it**), the client credentials grant between services, why the implicit grant is discouraged, ID tokens vs access tokens, Keycloak's realms, clients and scopes |
| 7 | Validating tokens | The signature, `iss`, `aud` and `exp`; the `alg: none` and key-confusion attacks; JWKS endpoints and key rotation; short-lived access tokens with refresh-token rotation; logout, and why revoking a JWT is hard; check: four validators with one flaw each (**try first**) |
| C3 | **Build checkpoint** (60 min) | Keycloak in Compose; a small command-line client gets a token with the client credentials grant and calls your API, which validates it through JWKS with issuer and audience checks; your own tests |
| 8 | Service-to-service trust | mTLS vs bearer tokens, zero-trust networking, least privilege for service accounts, one audience per service |
| 9 | Threat modeling | A data-flow diagram with trust boundaries, STRIDE (spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege) to find threats, then ranking them and choosing mitigations; you draw the diagram first (**try first**, after the explanation) |
| 10 | Secrets, supply chain and hardening | Secrets in environment variables, a vault or the platform's secret store (never in Git or images), rotation, dependency scanning, SBOMs (CycloneDX), pinned and verified dependencies, the lessons of Log4Shell; HTTPS everywhere, security headers, rate limiting and audit logging |
| C4 | **Build checkpoint** (60 min) | A one-page STRIDE threat model for the API and the notification service to come; a dependency scan and an SBOM in the build; security headers and an audit log of authentication events |
| 11 | Multi-tenancy and authorization models | Tenant isolation (a `tenant_id` on every row, PostgreSQL row-level security, a schema or a database per tenant) and what each costs, noisy neighbours and per-tenant quotas, the tenant in every token, log line and cache key; RBAC, ABAC and relationship-based access (Google Zanzibar, OpenFGA), a central policy decision point vs checks scattered through the code. **Bug hunt**: a cache key without the tenant |
| 12 | Privacy and data protection | Classifying data (PII, secrets, payment data), encryption in transit vs at rest vs per field, envelope encryption with a key management service and key rotation, the right to erasure (GDPR Article 17) across backups, logs and event streams, crypto-shredding, retention policies, keeping PII out of logs, tamper-evident audit logs |
| 13 | API security and SSRF | The OWASP API Security Top 10 (2023) next to the Top 10 for web applications: broken object-level, property-level and function-level authorization, unrestricted resource consumption (page sizes, uploads, expensive queries), forgotten API versions, trusting other services' responses; server-side request forgery, when a URL from a user makes your server call internal addresses or the cloud metadata service: allowlists, no redirects, network rules; the PortSwigger SSRF labs. **Bug hunt**: a link-preview endpoint |
| C5 | **Build checkpoint** (60 min) | Add tenants (organizations) to your API and isolate them with PostgreSQL row-level security, proven by your own tests that one tenant can't read or change another's rows; encrypt one PII column with envelope encryption (a local key stands in for the key service) and add a delete-my-data endpoint that crypto-shreds it |

</div>

</details>

**Resources for web security**

- **Primary:** [PortSwigger Web Security Academy](https://portswigger.net/web-security): free, hands-on labs. Do the SQL injection, XSS, access control, authentication and [SSRF](https://portswigger.net/web-security/ssrf) labs.
- [OWASP Top 10](https://owasp.org/www-project-top-ten/): the 2025 edition is current. For APIs, add the [OWASP API Security Top 10 (2023)](https://api-security.owasp.org/editions/2023/en/0x11-t10/).
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/): read the Authentication, Password Storage, Session Management and JWT sheets, and the [SSRF prevention sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html).
- [Spring Security reference](https://docs.spring.io/spring-security/reference/index.html): 7.2 is the current stable release. Its [OAuth2 section](https://docs.spring.io/spring-security/reference/servlet/oauth2/index.html) covers clients and resource servers, and its [passkeys page](https://docs.spring.io/spring-security/reference/servlet/authentication/passkeys.html) shows the WebAuthn setup.
- [RFC 9700: Best Current Practice for OAuth 2.0 Security](https://www.rfc-editor.org/rfc/rfc9700): public clients must use PKCE, and the implicit grant should not be used. [oauth.net: PKCE](https://oauth.net/2/pkce/) explains PKCE in one page.
- [OWASP Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html): data-flow diagrams, trust boundaries and STRIDE.
- Supply chain: [OWASP Dependency-Check](https://owasp.org/www-project-dependency-check/) (has a Gradle plugin) and [CycloneDX](https://cyclonedx.org/) for software bills of materials (SBOMs).
- [Dev.java: Security fundamentals](https://dev.java/learn/security/): encryption, digital signatures and certificates with the JDK.
- [Testcontainers: Securing Spring Boot with Keycloak](https://testcontainers.com/guides/securing-spring-boot-microservice-using-keycloak-and-testcontainers/)

**Resources for security at scale** (Lessons 11 and 12)

- **Primary:** OWASP's [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) and [Cryptographic Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html)
- [PostgreSQL: Row Security Policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)
- [Zanzibar: Google's Consistent, Global Authorization System (2019)](https://research.google/pubs/zanzibar-googles-consistent-global-authorization-system/) and [OpenFGA](https://openfga.dev/docs), an open-source system built on its ideas
- [Envelope encryption (Google Cloud KMS)](https://docs.cloud.google.com/kms/docs/envelope-encryption)
- [GDPR Article 17: right to erasure](https://gdpr-info.eu/art-17-gdpr/)
- Tenant isolation, from the AWS Well-Architected SaaS Lens: the [silo](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/silo-isolation.html), [pool](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/pool-isolation.html) and [bridge](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/bridge-model.html) models

**On Synapse**

- [Authentication & Authorization](/synapse/system-design-from-first-principles/production-engineering/authn-authz) (System Design)

**Build**

- Lock down your API with Spring Security and ownership checks. Then try to break it using what you learned in the PortSwigger labs.
- Write a STRIDE threat model for the API, and add a dependency scan to its build.
- Add tenants (customer organizations) to the API, isolate them with row-level security, and prove it with tests.
- Encrypt one column of personal data with envelope encryption. Then build a delete-my-data flow that crypto-shreds it: it destroys the key, so nobody can read the data again.

### U30 Scale basics, caching, messaging and Redis

You learn what changes when one server is not enough: load balancers, caches, replicas and message queues. The messaging half replaces boot.dev's Learn Pub/Sub Architecture course.

<details>
<summary><strong>Lesson plan:</strong> 15 lessons and 4 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | The system design mindset | Functional vs non-functional requirements, p99 latency, availability nines as downtime per year, durability, consistency, the 4-step method |
| 2 | Back-of-the-envelope estimation | Powers of 10, 86,400 seconds ≈ 10^5, from daily users to average and peak requests per second, bandwidth, storage over 5 years; 10 million daily users uploading 2 photos a day, computed by you first |
| 3 | Stateless tiers and load balancers | Separating the web and database tiers, why sessions in server memory break horizontal scaling, stateless servers behind a load balancer, where the state goes instead |
| 4 | CDNs and a first design | Push vs pull CDNs, `Cache-Control` and offloading origin traffic; then a V1 design for a global media platform, each component justified (**try first**) |
| C1 | **Build checkpoint** (60 min) | Two stateless instances of your API behind Nginx in Compose, and the feed endpoint's p50, p95 and p99 latency measured under a simple load: the baseline for C2 |
| 5 | Caching patterns | Cache-aside vs write-through vs write-behind, a local cache (Caffeine) vs Redis, invalidation strategies and their consistency windows; a production symptom to diagnose. **Compare** |
| 6 | Caching disasters | Penetration (caching `null`s, Bloom filters), stampede (request coalescing, a lock, early refresh), avalanche (TTL jitter); production symptoms to diagnose |
| 7 | Redis fundamentals | The single-threaded event loop, strings, hashes, lists, sets, sorted sets and streams with a use for each, TTLs and eviction policies (sampled LRU), persistence with RDB and AOF, Lettuce vs Jedis |
| 8 | Redis from Spring | Spring Data Redis and serializers, `@Cacheable` and `@CacheEvict` (proxies again), rate limiting with `INCR` and `EXPIRE`, a leaderboard on a sorted set, pub/sub and streams, distributed locks and their caveats (fencing comes in U40). **Bug hunt**: the `@Cacheable` method that never caches |
| C2 | **Build checkpoint** (60 min) | Cache the feed endpoint (cache-aside, a TTL with jitter, invalidated on new posts), rate-limit login, add a leaderboard on a sorted set; your own tests with Redis in Testcontainers, and the latency against the C1 baseline |
| 9 | Leader-follower replication | Synchronous vs asynchronous replication, replication lag, read-your-own-writes and monotonic reads (and their fixes), failover and split-brain; production symptoms to diagnose |
| 10 | Multi-leader replication | When multi-region writes are justified, write conflicts, last-write-wins and clock skew, CRDTs at an intuitive level |
| 11 | Messaging and RabbitMQ | Decoupling, smoothing spikes, fan-out; producers, consumers and queues; exchanges (direct, topic, fanout), bindings and routing keys; Spring AMQP (`RabbitTemplate`, `@RabbitListener`) |
| 12 | Delivery guarantees | At-most-once vs at-least-once, acknowledgements, redelivery, retries with backoff, dead-letter queues, idempotent consumers with a processed-messages table, why "exactly once" is mostly a myth; a consumer that charges a card and crashes before acknowledging (**prove it**) |
| C3 | **Build checkpoint** (60 min) | The notification service, split out of your API, consumes "post created" events from RabbitMQ with manual acknowledgements, retries with backoff, a dead-letter queue for poison messages and an idempotent consumer; your own tests with RabbitMQ in Testcontainers |
| 13 | Kafka | Topics as logs, partitions and ordering within one partition, keys, offsets and consumer groups (rebalancing), retention vs compaction, replication, Spring for Apache Kafka and its dead-letter topics (Kafka has no built-in DLQ). **Compare**: RabbitMQ vs Kafka |
| 14 | Schemas and event patterns | JSON vs Avro or Protobuf, schema evolution, the dual-write problem and the transactional outbox, event-driven architecture, sagas in overview; scheduled bulk jobs with Spring Batch in overview (reading, processing and writing in chunks, restarting where a failed job stopped); committing offsets vs side effects (**prove it**, with Kafka) |
| 15 | Probabilistic structures and skip lists | Trading exactness for memory: a Bloom filter's bit array and k hash functions (no false negatives, tunable false positives), HyperLogLog counting distinct visitors in about 12 KB (Redis `PFADD` and `PFCOUNT`), the Count-Min sketch for heavy hitters and top-K, skip lists as the ordered structure behind Redis sorted sets and `ConcurrentSkipListMap` |
| C4 | **Build checkpoint** (60 min) | Move the notification service to Kafka: a consumer group, events keyed for ordering, a dead-letter topic and the idempotent consumer kept; your own tests with Kafka in Testcontainers (an outbox in the API is the stretch goal) |

</div>

</details>

**Resources for messaging**

- **Primary:** [RabbitMQ tutorials](https://www.rabbitmq.com/tutorials): six core tutorials with Java versions, from Hello World to RPC.
- [Spring AMQP reference](https://docs.spring.io/spring-amqp/reference/)
- [Apache Kafka quickstart](https://kafka.apache.org/quickstart): Kafka 4.4.
- [Confluent Developer courses](https://developer.confluent.io/courses/): Kafka 101, Kafka Streams 101 and Schema Registry 101.
- [Spring for Apache Kafka reference](https://docs.spring.io/spring-kafka/reference/)
- [Testcontainers: Testing a Spring Boot Kafka listener](https://testcontainers.com/guides/testing-spring-boot-kafka-listener-using-testcontainers/)

**Resources for Redis**

- **Primary:** [Redis docs](https://redis.io/docs/latest/), especially [Data types](https://redis.io/docs/latest/develop/data-types/)
- Java clients: [Jedis guide](https://redis.io/docs/latest/develop/clients/jedis/) and [Lettuce guide](https://redis.io/docs/latest/develop/clients/lettuce/)
- [Spring Data Redis reference](https://docs.spring.io/spring-data/redis/reference/)
- [Redis probabilistic data types](https://redis.io/docs/latest/develop/data-types/probabilistic/): Bloom filter, HyperLogLog, Count-Min sketch and top-K.

**On Synapse**

- [Estimation & the Numbers](/synapse/system-design-from-first-principles/foundations/estimation-and-numbers) (System Design)
- [Load Balancing & Gateways](/synapse/system-design-from-first-principles/building-blocks/load-balancing-and-gateways) (System Design)
- [Caching](/synapse/system-design-from-first-principles/building-blocks/caching) (System Design)
- [Redis](/synapse/system-design-from-first-principles/key-technologies/redis) (System Design)
- [Design a Rate Limiter](/synapse/system-design-from-first-principles/case-studies/rate-limiter) (System Design)
- [Queues & Brokers](/synapse/system-design-from-first-principles/building-blocks/queues-and-brokers) (System Design)
- [Idempotency & Exactly-once](/synapse/system-design-from-first-principles/patterns/idempotency-and-exactly-once) (System Design)
- [Kafka](/synapse/system-design-from-first-principles/key-technologies/kafka) (System Design)
- [Encoding & Schema Evolution](/synapse/system-design-from-first-principles/data-foundations/encoding-and-evolution) (System Design)
- [Event-driven: CQRS, Outbox & CDC](/synapse/system-design-from-first-principles/patterns/event-driven-cqrs-outbox-cdc) (System Design)
- [Multi-step Processes & Sagas](/synapse/system-design-from-first-principles/patterns/multi-step-processes-and-sagas) (System Design)

**Build**

- Cache your API's feed endpoint, rate-limit the login endpoint, and add a leaderboard using a sorted set. Measure latency before and after.
- A notification service, split out of your API, that consumes "post created" events. Run it over RabbitMQ first and then Kafka, with a dead-letter queue and an idempotent consumer (one that can safely receive the same message twice).

### U31 Design patterns

You learn the classic patterns, each one starting from the problem it solves. Before you read a lesson, say in one line how you would handle its problem.

<details>
<summary><strong>Lesson plan:</strong> 9 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Builder | Telescoping constructors, a builder for immutable objects (validation in `build()`), builders next to records, test-data builders |
| 2 | Factories | Static factory methods, Factory Method (a subclass or a `Supplier` decides), Abstract Factory for families of objects, why Spring's beans make many factories unnecessary |
| 3 | Singleton done right | Why global singletons hurt tests, double-checked locking and why it needs `volatile`, the `enum` singleton and the holder idiom (lazy class initialization), Spring singletons vs the pattern; Java signatures for three patterns, critiqued for coupling |
| C1 | **Build checkpoint** (60 min) | Test-data builders for your API's tests and a factory that picks a notification channel in the notification service, with your own tests |
| 4 | Adapter and Facade | Wrapping a third-party SDK behind your own port (U26's adapters), simplifying a subsystem behind a facade, a first look at anti-corruption layers |
| 5 | Decorator and Proxy | Stacking behavior without subclasses (`BufferedInputStream`, unmodifiable views, retry and logging wrappers), proxies for lazy loading, caching and authorization (Hibernate and Spring again), Decorator vs Proxy |
| 6 | Strategy and Template Method | Swapping algorithms at run time (pricing rules, eviction policies, routing), strategies as lambdas, Template Method (inheritance) vs Strategy (composition) |
| C2 | **Build checkpoint** (60 min) | Refactor one rigid `switch` in your API into Strategy, keeping its tests green; find two real Decorators in the JDK and one in your own code, explained in your notes |
| 7 | State | Finite state machines (a vending machine, a payment's lifecycle), state objects vs an enum with behavior vs a sealed type with a `switch`, valid transitions, persisting the state; State vs Strategy (**prove it**). **Compare** |
| 8 | Observer | In-process publish-subscribe, slow and failing listeners, the lapsed-listener memory leak, Spring's application events and `@TransactionalEventListener`, Observer vs a message broker. **Bug hunt**: the listener that's never removed |
| 9 | Command and Chain of Responsibility | Commands as objects (undo and redo stacks, job queues; your key-value store's commands), chains of handlers (servlet filters, Spring Security's filter chain, interceptors); check: four rapid-fire scenarios, the best pattern for each and why not another |
| C3 | **Build checkpoint** (60 min) | Model one lifecycle in your API (a chirp's moderation, for example) with the State pattern, with your own tests for every valid and invalid transition |

</div>

</details>

**Resources**

- [Refactoring Guru: Design Patterns in Java](https://refactoring.guru/design-patterns/java)

**On Synapse**

- [Introduction to Design Patterns](/synapse/low-level-design/design-patterns/introduction-design-patterns) (Low Level Design)

**Build:** test-data builders for your API's tests, one rigid `switch` refactored into Strategy, and one lifecycle modeled with the State pattern.

### U32 Testing strategy

You learn what to test, at which level, and how to tell whether your tests are any good. Like U27, it comes before the capstone because interviews at every level test it.

<details>
<summary><strong>Lesson plan:</strong> 8 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | What makes a test valuable | Protection against regressions, resistance to refactoring, fast feedback and maintainability, and why they trade off; tests coupled to implementation details; rating five of your own tests before the feedback |
| 2 | Test doubles and what to mock | Dummies, stubs, fakes, spies and mocks; mocking only what other systems can observe (an email gateway, a message bus) and using the real thing for what only your service uses (its database, in Testcontainers); why "mock everything" suites pass while production fails |
| 3 | Choosing the mix | Unit tests, Spring test slices, integration and end-to-end tests; the pyramid vs the trophy; a fast, trustworthy suite for one Spring Boot service; writing a test plan. **Compare** |
| C1 | **Build checkpoint** (60 min) | Rate five of your existing tests on the four properties and rewrite the two weakest; write a one-page test plan for your API |
| 4 | Contract tests | Why cross-service end-to-end tests are slow and flaky, consumer-driven contracts with Pact (the consumer's expectations, the pact file, provider verification), message pacts for events |
| 5 | Property-based testing | Properties vs examples, generators, round-trip and invariant properties, shrinking to a minimal failing case, jqwik (write and run these tests yourself: its author asks AI agents not to use it) |
| C2 | **Build checkpoint** (60 min) | A Pact contract test between your API and the notification service, for the HTTP call or the event; jqwik properties for the key-value store's command parser, written and run by you |
| 6 | Mutation testing | Mutants and mutation operators, killed vs surviving mutants, mutation score vs line coverage (**prove it**), reading a PIT report, equivalent mutants; predicting which mutants survive in a function with 100% line coverage |
| 7 | Flaky and concurrent tests | The usual causes (time, order, shared state, async timing, the network) and the fix for each (an injected `Clock`, isolation, waiting for a condition instead of sleeping), testing thread safety with many threads and a start latch, what jcstress adds. **Bug hunt** |
| 8 | Testing in production | Canary releases, feature flags and kill switches, gradual rollouts, dark launches, synthetic monitoring, flag debt |
| C3 | **Build checkpoint** (60 min) | A PIT report for one core module, with every surviving mutant killed or justified; then find and fix a planted flaky test |

</div>

</details>

**Resources**

- **Primary:** [Unit Testing Principles, Practices, and Patterns (Vladimir Khorikov, 2020)](https://www.manning.com/books/unit-testing): the best book on what to test and how.
- [Spring Boot: Testing](https://docs.spring.io/spring-boot/reference/testing/index.html) and [Testcontainers guides](https://testcontainers.com/guides/)
- [Pact](https://docs.pact.io/): consumer-driven contract testing for HTTP and message integrations, with a [JVM implementation](https://docs.pact.io/implementation_guides/jvm).
- [jqwik](https://jqwik.net/docs/current/user-guide.html): property-based testing on the JUnit Platform. Its author asks that AI coding agents not use it, so write and run these tests yourself.
- [PIT](https://pitest.org/): mutation testing for Java.
- [jcstress](https://openjdk.org/projects/code-tools/jcstress/): OpenJDK's harness for concurrency stress tests.

**On Synapse**

- [Deployment Strategies](/synapse/system-design-from-first-principles/production-engineering/deployment-strategies) (System Design)

**Build:** rate five of your existing tests on the four properties from Lesson 1, and fix the weakest. Add a Pact contract test between your API and the notification service, property-based tests for a parser, and a PIT report for your core module. Then find and fix a planted flaky test.

### U33 AI-assisted development and the capstone

★ Expert unit. You learn to work with a coding agent and to review its output like a senior. Then you build the capstone. It is the single most important item on your resume, so don't rush it.

Don't use AI while you learn a fundamental for the first time, or for security-sensitive code that you can't fully review.

<details>
<summary><strong>Lesson plan:</strong> 11 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | How coding agents work | Context, tools and the agent loop (your U12 agent), tasks with clear goals, constraints and acceptance criteria, project instruction files (such as `CLAUDE.md` or `AGENTS.md`), plan first, small steps, the agent writing and running tests |
| 2 | Reviewing AI output like a senior | Correctness, edge cases, security, performance and readability; when not to use AI; helpful vs harmful offloading; understanding generated code (predict, explain, test the edge cases, re-implement a variant); keeping your own skills sharp |
| C1 | **Build checkpoint** (60 min) | An AI agent adds a feature to your U26 API from a spec, while you review every line of its diff and log each correction; then you build a similar feature without AI and compare (the one build where the agent writes the code, because reviewing it is the skill) |
| 3 | Scoping the capstone | The capstone requirements, choosing the project (the ticket-booking engine is recommended), services, data stores and events, a first architecture diagram and ADRs, all drafted by you first (**try first**) |
| 4 | Modeling the booking domain | Show, Seat, SeatStatus (available, locked, booked), Booking and Payment, aggregate boundaries and the no-double-booking invariant |
| 5 | The race and the deadlock | Two users booking `[A1, A2]` and `[A2, A1]`: the double-booking race and the circular wait (**prove it**), traced interleaving by interleaving. **Bug hunt** |
| 6 | A concurrency strategy | Fine-grained seat locks in a canonical order, with a lock TTL for abandoned payments, vs optimistic locking with versions vs database constraints and `SELECT … FOR UPDATE`; why in-memory locks fail across instances. **Compare** |
| C2 | **Build checkpoint** (60 min) | Capstone slice 1: the services' skeleton, the Flyway schema and the booking core (`SeatLockManager`, `BookingService`), with a JUnit test that fires 100 concurrent bookings and finds no double booking and no deadlock |
| 7 | Reviewing the booking core | Your `SeatLockManager` and `BookingService` reviewed for races, leaked locks and SOLID violations (**try first**) |
| 8 | CI with GitHub Actions | Workflow anatomy, Gradle caching, Testcontainers in CI, U29's dependency scan, building and publishing an image on every pull request, branch protection |
| 9 | Ready for production | Structured JSON logs with correlation IDs, Actuator health groups, basic Micrometer metrics, OpenAPI docs, a README with an architecture diagram and 2-3 ADRs, deploying to a public URL (cost, secrets, the database) |
| 10 | LLM features in production | Choosing a feature worth a model call, prompts as versioned code, evals (a golden set, assertions and rubric grading, an LLM grader checked against human labels, regression evals in CI), guardrails (prompt injection from users and retrieved text, validating outputs, PII in prompts), latency and cost (streaming tokens over SSE, prompt caching, smaller models for easy requests, token budgets), timeouts, retries and fallbacks, tracing each call with its tokens and cost |
| 11 | Agents and MCP in a Spring service | Spring AI or LangChain4j inside a service (a chat client, tool calling, structured output), workflows vs autonomous agents and when each fits, the Model Context Protocol (servers exposing tools and resources, clients, transports), least privilege and human approval for tools that change data, testing a feature whose output varies |
| C3 | **Build checkpoints** (60 min each) | The rest of the capstone requirements in slices C3a-C3g: (a) the review's revision goal and authentication; (b) events between services with an idempotent consumer; (c) Redis caching and Docker Compose; (d) U32's test strategy, a Pact contract test and a PIT report, and U29's threat model; (e) CI with the dependency scan and image publishing; (f) logging, health checks, metrics, the README, OpenAPI docs, ADRs and the public deployment; (g) one LLM feature (natural-language search over shows, for example) with an eval set that runs in CI, a token budget per request and a prompt-injection test |

</div>

</details>

**Capstone: minimum requirements**

- Two or three Spring Boot services, for example an API plus a background worker
- PostgreSQL with Flyway migrations, Redis caching, and Kafka or RabbitMQ events between services
- Authentication with Spring Security (JWT or Keycloak)
- Unit tests plus integration tests against real dependencies with Testcontainers
- A short test strategy (which tests run at which level), one consumer-driven contract test between services, and a mutation-testing report for the core module (see [U32](#u32-testing-strategy))
- A one-page threat model, and a dependency scan in CI
- Structured logging, Actuator health checks and basic metrics
- Docker Compose for local development
- GitHub Actions CI that builds, tests and publishes an image on every pull request
- Deployed to a public URL
- README with an architecture diagram, OpenAPI docs and two or three architecture decision records (ADRs)

**Project ideas:** event ticketing with seat reservations (hard concurrency), a URL shortener with click analytics, an expense-splitting app, or a job board with email alerts. The lesson plan above uses event ticketing.

**Resources for AI-assisted development**

- **Primary:** [MIT Missing Semester 2026: Agentic Coding](https://missing.csail.mit.edu/2026/agentic-coding/) (lecture and notes).
- [How Should I Use AI as a College Student? (Tobias Dürschmid, 2026)](https://tobiasduerschmid.github.io/blog/how-should-i-use-ai-as-a-college-student/): the research on when AI helps learning and when it hurts it, with ready-made prompting patterns. It is just as relevant for working engineers learning new skills.
- [Claude Code overview](https://code.claude.com/docs/en/overview): runs in the terminal and has a JetBrains plugin for IntelliJ. The page links to free [Claude Academy](https://academy.claude.com/) courses. Other assistants, such as JetBrains AI Assistant or GitHub Copilot, teach the same skills.

**Resources for the capstone**

- [Testcontainers guides](https://testcontainers.com/guides/), especially [replacing H2 with a real database](https://testcontainers.com/guides/replace-h2-with-real-database-for-testing/) and [jOOQ and Flyway with Testcontainers](https://testcontainers.com/guides/working-with-jooq-flyway-using-testcontainers/)
- [GitHub Actions: Building and testing Java with Gradle](https://docs.github.com/en/actions/tutorials/build-and-test-code/java-with-gradle)
- [Docker Compose docs](https://docs.docker.com/compose/)

**Resources for LLM features** (Lessons 10 and 11)

- **Primary:** [AI Engineering (Chip Huyen, 2025)](https://www.oreilly.com/library/view/ai-engineering/9781098166298/)
- [Building effective agents (Anthropic)](https://www.anthropic.com/engineering/building-effective-agents)
- [Model Context Protocol](https://modelcontextprotocol.io/) and the [Spring AI reference](https://docs.spring.io/spring-ai/reference/) on MCP and tool calling
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)
- [Your AI Product Needs Evals (Hamel Husain)](https://hamel.dev/blog/posts/evals/)
- [vLLM documentation](https://docs.vllm.ai/), to see how model serving works. Know the basics: GPU batching, the KV cache, and why long contexts cost more.

**On Synapse**

- [Design Ticketmaster](/synapse/system-design-from-first-principles/case-studies/ticketmaster) (System Design)
- [Inventory Reservations at Scale in PostgreSQL](/synapse/system-design-from-first-principles/reference/inventory-reservations-postgres) (System Design)

**Build**

- Use an agent to add a feature to your U26 API. Review every line of its diff and write down what you had to correct. Then build a similar feature yourself without AI, and compare. What did the agent get wrong, and what did you learn only by doing it yourself?
- The capstone, including one LLM feature with an eval set (example inputs with known good answers) that runs in CI, a token budget per request and a prompt-injection test.

The capstone keeps growing in U37 and in U40 to U43.

### U34 Interview readiness

★ Expert unit. You learn dynamic programming, the last big algorithm topic. Then you practice every kind of interview and start applying.

<details>
<summary><strong>Lesson plan:</strong> 15 lessons and 4 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | The dynamic programming framework | Overlapping subproblems and optimal substructure, the state in plain English ("what does `dp[i]` mean?"), the recurrence, base cases, memoized top-down → bottom-up table → space-optimized |
| 2 | Linear DP and knapsack | House robber, coin change (number of ways vs fewest coins; greedy's failure from U14), 0/1 knapsack from 2D to 1D with a backwards loop, unbounded knapsack with a forwards loop |
| 14 | Grid DP and the longest increasing subsequence | Counting paths in a grid (with obstacles too), the cheapest path, the largest square of 1s, one row instead of a table; the longest increasing subsequence with `dp[i]` as the best length that ends at `i` in O(N²), then O(N log N) with a `tails` array and the lower bound from U08, and why `tails` is not the subsequence itself (**prove it**) |
| 3 | Two-string DP | Longest common subsequence and edit distance, filling and reading the table, what `dp[i][j]` means (**prove it**), two rows instead of a table |
| 15 | Palindrome DP | Subsequence vs substring; the longest palindromic subsequence with `dp[i][j]` over a range of the string, or as the longest common subsequence of the string and its reverse, and the fewest insertions that make a palindrome; the longest palindromic substring. **Compare**: a DP table vs expanding around each center, both O(N²) in time, but O(N²) vs O(1) in extra space |
| 4 | State-machine, interval and tree DP | Stock trading with a cooldown as states, interval DP (burst balloons: choose the last one), tree DP returning a pair (house robber III) |
| C1 | **Build checkpoint** (60 min) | Three classic DP problems, each written memoized, tabulated and space-optimized, with your own tests, and each version's cost against your prediction. **Compare** |
| 5 | Bit manipulation | AND, OR, XOR and shifts, XOR tricks, `n & (n - 1)`, setting, clearing and testing bits, `>>` vs `>>>`, `Integer.bitCount`. **Bug hunt**: a signed shift |
| 6 | Bitmask DP | Subsets as bitmasks and iterating over them, the traveling salesman with Held-Karp in O(2^n × n²), partitioning into K equal subsets |
| C2 | **Build checkpoint** (60 min) | Held-Karp and partition-into-K-subsets with your own tests, timed against brute-force permutations for n from 8 to 14 |
| 7 | The coding interview | Clarifying questions, brute force first, deriving the optimal invariant, a dry run on edge cases, complexity, surviving two constraint changes; then a live mock on an unseen hard problem, with your score predicted first, and scored by yourself before any feedback (**try first**) |
| 8 | The low-level design interview | The elevator mock in 5 checkpoints: requirements, entities and boundaries, patterns (Strategy, State, Observer), thread-safe dispatch, then two curveballs (VIP floors and a freight-only elevator; fire mode); predict your score first, and score yourself before any feedback (**try first**) |
| C3 | **Build checkpoint** (60 min) | Implement your elevator design's core (`ElevatorController`, `ElevatorCar`, `DispatchStrategy`) with thread-safe request handling, and show with your own tests that both curveballs fit without rewriting the core classes |
| 9 | Java and Spring interview drill | Collections internals, `equals` and `hashCode`, immutability, concurrency, garbage-collection basics, streams; dependency injection, bean scopes, `@Transactional` pitfalls, N+1, the Spring Security flow (**try first**: a review of earlier units) |
| 10 | SQL interview drill | Joins, indexes and transactions as a review, isolation levels included (U23, Lesson 7): read committed, repeatable read and serializable, and the anomalies each allows (**try first**; the depth comes in U38) |
| 11 | System design interview basics | The 4-step method again, then a URL shortener designed by you at a junior or mid-level standard (**try first**) |
| 12 | Portfolio, resume and applying | Pinning the capstone and two best projects, READMEs that show them off, impact-focused resume bullets and keywords, LinkedIn, targeted applications, referrals and Java user groups; preparing behavioral stories |
| 13 | The low-level design problem bank | Class diagrams in UML or Mermaid notation (classes, interfaces, association vs composition vs inheritance, multiplicity), then a 20-minute drill from requirements to entities, boundaries and patterns on each of: a parking lot, a thread-safe LRU cache, an in-code rate limiter, an in-memory pub-sub, a task scheduler with delays and retries, and expense splitting (**try first**, after the notation) |
| C4 | **Build checkpoint** (60 min) | Portfolio polish: READMEs for the capstone and your two best projects (what it does, an architecture diagram, how to run and test it, the decisions made), pinned on GitHub |

</div>

</details>

**Resources**

- **Primary:** [boot.dev Learn to Find a Job](https://www.boot.dev/courses/learn-job-search): strategy, projects, GitHub profile, resume, LinkedIn, applying, networking, interviewing and relocation. Take it as it is, then add the Java interview prep in this unit.
- [Tech Interview Handbook](https://www.techinterviewhandbook.org/): free guide to resumes, interviews and offer negotiation.
- Low-level design: [awesome-low-level-design](https://github.com/ashishps1/awesome-low-level-design) as a problem bank, and [Mermaid class diagrams](https://mermaid.js.org/syntax/classDiagram.html) or [UML Distilled (Martin Fowler)](https://martinfowler.com/books/uml.html) for the notation.
- [LeetCode Top Interview 150](https://leetcode.com/studyplan/top-interview-150/) and [NeetCode](https://neetcode.io/roadmap) for coding rounds.

**On Synapse**

- [Dynamic Programming: Memoization and Tabulation](/synapse/dsa-helmsman/advanced-topics/dynamic-programming/introduction-to-dp) (DSA Helmsman, private)
- [0/1 Knapsack](/synapse/dsa-helmsman/advanced-topics/dynamic-programming/0-1-knapsack/0-1-knapsack) (DSA Helmsman, private)
- [Unique Paths in a Grid](/synapse/dsa-helmsman/advanced-topics/dynamic-programming/pattern-2d-grid/problems/grid-unique-paths/grid-unique-paths) (DSA Helmsman problem, private)
- [Longest Increasing Subsequence](/synapse/dsa-helmsman/advanced-topics/dynamic-programming/longest-increasing-subsequence/longest-increasing-subsequence) (DSA Helmsman, private)
- [Longest Common Subsequence](/synapse/dsa-helmsman/advanced-topics/dynamic-programming/longest-common-subsequence/longest-common-subsequence) (DSA Helmsman, private)
- [Edit Distance](/synapse/dsa-helmsman/advanced-topics/dynamic-programming/edit-distance/edit-distance) (DSA Helmsman, private)
- [Longest Palindromic Subsequence](/synapse/dsa-helmsman/advanced-topics/dynamic-programming/longest-palindromic-subsequence/longest-palindromic-subsequence) (DSA Helmsman, private)
- [Longest Palindromic Substring](/synapse/dsa-helmsman/advanced-topics/dynamic-programming/longest-palindromic-substring/longest-palindromic-substring) (DSA Helmsman, private)
- [Matrix Chain Multiplication](/synapse/dsa-helmsman/advanced-topics/dynamic-programming/matrix-chain-multiplication/matrix-chain-multiplication) (DSA Helmsman, private)
- [Bit Manipulation: Representation, Operators and Tricks](/synapse/dsa-helmsman/algorithms/bit-manipulation/introduction-to-bits-and-tricks) (DSA Helmsman, private)
- [The Delivery Framework](/synapse/system-design-from-first-principles/interview-playbook/delivery-framework) (System Design)
- [Design a URL Shortener](/synapse/system-design-from-first-principles/case-studies/url-shortener) (System Design). Open it after your own attempt in Lesson 11

**Practice**

- 100-150 problems across all patterns, timed at 35 minutes each
- One mock coding interview a week, four mock low-level design interviews and two mock system design interviews
- Behavioral answers: prepare a few stories in the situation-task-action-result format

After this unit, you're ready to apply for backend jobs. You can study Phase 2 alongside a job or full time.

[↑ Back to the path at a glance](#the-path-at-a-glance)

---

## Phase 2: Senior engineer (U35-U43)

Senior means you own production systems end to end, and others can rely on your judgment. Expect 2 to 5 years on the job.

Learn these topics alongside your work. Apply each one to a system you own, or to your capstone, rather than studying it in isolation. The goal is depth: you understand why your code behaves the way it does under real production load.

**Habits to build:** thorough code reviews, owning features from design to production, writing short design docs, and mentoring one or two juniors.

**Phase 2 is done when** you lead projects of a quarter or more, your services run reliably in production, and teammates come to you for technical decisions.

### U35 JVM architecture and garbage collection

★ Expert unit. You learn how the JVM loads, compiles and runs your code, and how it frees memory.

<details>
<summary><strong>Lesson plan:</strong> 10 lessons and 4 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Lambdas and streams under the hood, revisited | `invokedynamic`, `LambdaMetafactory` and hidden classes, lazy pipelines; reading `javap -c -v` for lambdas and for records (`ObjectMethods` bootstraps their `equals`, `hashCode` and `toString`) (**try first**: a review of U06) |
| 2 | Class loading | Loading, linking (verify, prepare, resolve) and initialization (`<clinit>`), the bootstrap, platform and application class loaders, parent delegation, `ClassNotFoundException` vs `NoClassDefFoundError`, class unloading and metaspace leaks. **Bug hunt**: a `NoClassDefFoundError` |
| 3 | Runtime memory and object layout | Heap, metaspace, code cache and thread stacks, a stack frame's local variables and operand stack, the object header (mark word, class pointer), compressed references, alignment and padding measured with JOL, compact object headers (a product feature since JDK 25, on by default since JDK 27), and where the object model is heading: value classes with no identity (Project Valhalla) and lazy constants, both still changing |
| C1 | **Build checkpoint** (60 min) | `javap -c -v` on a class with lambdas and records, annotated in your notes; then the sizes of five objects measured with JOL against your predictions |
| 4 | JIT compilation | The interpreter, tiered compilation (C1, C2), profiling and hot methods (`-XX:+PrintCompilation`), inlining and megamorphic calls, escape analysis (scalar replacement and lock elision, not stack allocation), deoptimization, warm-up |
| 5 | How garbage collection finds garbage | Why not reference counting (cycles), GC roots, reachability and marking, the weak generational hypothesis, stop-the-world pauses and safepoints |
| 6 | Generational collection | TLABs and bump-the-pointer allocation, Eden and the survivor spaces, minor GCs copying survivors, age and the tenuring threshold, promotion; an `Order` object from its TLAB through 3 minor GCs into the old generation (**prove it**); reading GC logs (`-Xlog:gc*`) |
| C2 | **Build checkpoint** (60 min) | Run an allocation-heavy program with `-Xlog:gc*` and `-Xlog:gc+age=trace`, predict and then read when objects get promoted, and compare the pauses under G1 and Parallel |
| 7 | G1 | Regions, young and mixed collections, remembered sets and card tables, concurrent marking, humongous objects, the pause-time goal, and when G1 struggles |
| 8 | ZGC and choosing a collector | Generational ZGC (colored pointers, load barriers, concurrent relocation), Parallel for throughput, Serial in small containers (Java 25's choice there; JDK 27 picks G1 everywhere), choosing by throughput, latency and footprint, the JVM's container awareness. **Compare** |
| 9 | Memory leaks and reference types | Leaks despite GC (static collections, `ThreadLocal` in thread pools, listeners, inner classes' hidden references, unbounded caches), weak, soft and phantom references, `WeakHashMap` and `Cleaner`; heap dumps: shallow vs retained size, the dominator tree, the path to the GC roots |
| C3 | **Build checkpoint** (60 min) | Find a planted `ThreadLocal` leak in a thread-pool service from a heap dump: record the GC-root path and the retained size in your notes, then fix it, with the heap flat again under load |
| 10 | Startup and footprint | Where JVM start-up time goes (class loading, linking, JIT warm-up), class data sharing, Project Leyden's AOT cache from a training run (JEP 483 in JDK 24; JEPs 514 and 515 in JDK 25), GraalVM native image (closed-world analysis, reflection metadata, Spring Boot's AOT processing, no JIT at run time), CRaC checkpoints, choosing by start-up time, peak throughput, memory and build complexity; the Foreign Function & Memory API (JEP 454) as the supported replacement for JNI and `Unsafe` memory access. **Compare** |
| C4 | **Build checkpoint** (60 min) | Measure the capstone's start-up time and memory three ways, each predicted first: a plain JVM, the JVM with an AOT cache from a training run, and a GraalVM native image if the build supports it; the numbers and the trade-offs in your notes |

</div>

</details>

**Know this about containers:** on Java 25, a container with one CPU or under about 1.8 GB of memory silently gets the Serial collector instead of G1. JDK 27 (a non-LTS release) makes G1 the default everywhere.

**Resources**

- **Primary:** [Java Performance, 2nd edition (Scott Oaks, 2020)](https://www.oreilly.com/library/view/java-performance-2nd/9781492056102/)
- Dev.java: [Security Tools and Garbage Collection](https://dev.java/learn/jvm/security-gc/)
- Startup: [Project Leyden](https://openjdk.org/projects/leyden/) with JEPs [483](https://openjdk.org/jeps/483), [514](https://openjdk.org/jeps/514) and [515](https://openjdk.org/jeps/515); [GraalVM Native Image](https://www.graalvm.org/latest/reference-manual/native-image/); [CRaC](https://openjdk.org/projects/crac/); [JEP 454: Foreign Function & Memory API](https://openjdk.org/jeps/454).

**On Synapse**

- [The Java Memory Model & Performance](/synapse/programming-languages/java/advanced/the-java-memory-model-and-performance) (Java)

**Build:** plant a memory leak and find it from a heap dump. Then compare your capstone's start-up time on a plain JVM, with an AOT cache, and as a native image.

### U36 The Java Memory Model and modern concurrency

★ Expert unit. You learn the rules that decide when one thread sees another thread's writes. Then you use locks, thread pools and virtual threads with confidence. Each topic ends with a broken snippet: diagnose it before you read the fix.

<details>
<summary><strong>Lesson plan:</strong> 9 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Why threads see stale data | CPU caches and store buffers, compiler and JIT reordering and hoisting (the loop that never sees a flag change), data races, the JMM as a contract. **Bug hunt** |
| 2 | Happens-before and safe publication | Program order, the monitor-lock, `volatile`, thread-start and join rules, transitivity; `volatile` gives visibility and ordering but not atomicity (**prove it**); `final` fields and safe publication |
| 3 | Locks | The monitor behind `synchronized`, `ReentrantLock` (`tryLock`, fairness, interruptible waits, `Condition`), `ReadWriteLock` and `StampedLock`, lock contention |
| 4 | Atomics, CAS and AQS | CAS loops, the ABA problem, `LongAdder` vs `AtomicLong` under contention, false sharing (cache lines, padding, `@Contended`), `AbstractQueuedSynchronizer` behind `ReentrantLock`, `CountDownLatch` and `Semaphore`. **Compare** |
| C1 | **Build checkpoint** (60 min) | A bounded blocking queue (a lock and two conditions) and a token-bucket rate limiter, each stress-tested by your own tests with many threads and a start latch |
| 5 | Thread pools | `ThreadPoolExecutor`'s core size, queue, maximum size and rejection handler, the unbounded `LinkedBlockingQueue` trap, `CallerRunsPolicy` as backpressure, sizing pools for CPU-bound vs I/O-bound work, shutdown, uncaught exceptions |
| 6 | `CompletableFuture` pipelines | `thenApply`, `thenCompose` and `thenCombine`, `allOf` and `anyOf`, which executor runs each stage (the common-pool trap), `exceptionally`, `handle` and `whenComplete`, timeouts |
| 7 | Deadlocks, livelocks and testing concurrent code | Reading a deadlock in a thread dump, lock ordering and `tryLock`, livelock and starvation, stress tests with latches, what jcstress can show that a stress test can't |
| C2 | **Build checkpoint** (60 min) | Reproduce a deadlock, diagnose it from a thread dump and fix it with lock ordering; show a visibility bug with your own stress test, then fix it |
| 8 | Virtual threads in depth | Continuations on carrier threads, mounting and unmounting at blocking calls, pinning (JEP 491 removed it for `synchronized` in JDK 24; native frames and class initialization still pin; the `jdk.VirtualThreadPinned` event), blocking file I/O and the extra carriers it triggers, why pooling virtual threads is wrong, `ThreadLocal` caches multiplied by a million threads |
| 9 | Scoped values, structured concurrency and the new bottlenecks | Removing thread limits moves the bottleneck to connection pools (limit it with a semaphore), scoped values (final in JDK 25), structured concurrency (still a preview API), the concurrent collections in review |
| C3 | **Build checkpoint** (60 min) | A virtual-thread service that exhausts its database connection pool under load: show the timeouts, then fix them with a bulkhead, pool sizing and timeouts, proven by your own load test |

</div>

</details>

**Resources**

- **Primary:** [Java Concurrency in Practice (Brian Goetz)](https://jcip.net/): from 2006, but still the definitive book on the memory model and thread safety.
- [Dev.java: Virtual Threads](https://dev.java/learn/api/virtual-threads/) for everything newer than the book.
- [JEP 142](https://openjdk.org/jeps/142): reducing false sharing with `@Contended`.

**On Synapse**

- [The Java Memory Model & Performance](/synapse/programming-languages/java/advanced/the-java-memory-model-and-performance) (Java)
- [Thread Pools & Executors](/synapse/low-level-design/multithreading-concurrency/thread-pools-and-executors) (Low Level Design)
- [Deadlock](/synapse/low-level-design/multithreading-concurrency/deadlock) (Low Level Design)
- [Concurrency: High-Level & Virtual Threads](/synapse/programming-languages/java/advanced/concurrency-high-level-and-virtual-threads) (Java)

**Build:** a thread-safe rate limiter and a bounded blocking queue, stress-tested with many threads.

### U37 Diagnostics, performance method and the kernel network stack

★ Expert unit. You learn a method for finding out why a system is slow, the tools that show you, and what the kernel does with your network traffic.

<details>
<summary><strong>Lesson plan:</strong> 14 lessons and 4 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | The vocabulary of performance | Latency vs throughput vs utilization vs saturation, percentiles (p50, p99, p99.9) vs averages, histograms |
| 2 | Little's Law | L = λW: requests in flight from the arrival rate and the latency (500 requests per second at 40 ms: **prove it**), sizing thread and connection pools, sanity-checking a benchmark, doubling the traffic |
| 3 | Queues and the hockey stick | Why waiting time explodes as utilization nears 100% (**prove it**), headroom, tail latency when one request fans out to many backends |
| 4 | The USE and RED methods | Utilization, saturation and errors for every resource (CPU, memory, disk, network, pools, locks), rate, errors and duration for every service, a first look at a Linux box (`uptime`, `vmstat 1`, `mpstat -P ALL 1`, `iostat -xz 1`, `pidstat 1`, `free -m`, `ss -s`); walking USE on a described service, one measurement at a time |
| C1 | **Build checkpoint** (60 min) | Size your capstone's thread and connection pools with Little's Law from measured latency and a target throughput, then a first USE pass on it under a simple load; numbers and reasoning in your notes |
| 5 | Load tests that tell the truth | Open vs closed workloads, coordinated omission, JVM warm-up, an arrival-rate test in Gatling or k6, reading percentiles over time. **Compare**: open vs closed |
| 6 | Capacity planning | From a load test to the instances needed at peak plus headroom, and the next bottleneck; your capstone at 3× today's peak (**try first**) |
| C2 | **Build checkpoint** (60 min) | Load-test the capstone at a target arrival rate with Gatling or k6, walk USE to the first bottleneck, and estimate the capacity needed for 3× the peak |
| 7 | The diagnostics toolkit | `jcmd` (thread dumps, virtual-thread JSON dumps, GC histograms), `jstat`, `jmap`, `jstack`, reading a thread dump, heap dumps again (shallow vs retained size, the dominator tree) |
| 8 | Flight Recorder and flame graphs | Starting and dumping JFR (about 1% overhead with the default settings), what JDK Mission Control shows (hot methods, allocation, lock contention, GC pauses, safepoints, `jdk.VirtualThreadPinned`), async-profiler's CPU vs allocation flame graphs; reading a simulated flame graph and dominator tree |
| 9 | Benchmarking with JMH | Why `System.nanoTime()` loops lie (warm-up, dead-code elimination, constant folding, on-stack replacement: **prove it**), JMH's `@Benchmark`, `@State`, warm-up iterations and forks, `Blackhole`. **Bug hunt**: spot what invalidates a broken benchmark |
| C3 | **Build checkpoint** (60 min) | Record the capstone under load with JFR, read the flame graph, fix the top hotspot and show the gain with the load test; then a JMH benchmark of the hot method that avoids dead-code elimination |
| 10 | NIO and off-heap memory | Heap vs direct `ByteBuffer`, why Netty pools direct buffers, channels and a non-blocking `Selector` loop over `epoll`, `FileChannel.transferTo` |
| 11 | Sockets and kernel queues | `socket`, `bind`, `listen` and `accept` inside the kernel, the SYN queue vs the accept queue, backlog and `somaxconn` overflows and what clients see, a SYN flood vs a slow `accept()` loop |
| 12 | Kernel buffers and the Nagle trap | `SO_SNDBUF` and `SO_RCVBUF`, Nagle's algorithm plus delayed ACKs adding 40-200 ms, `TCP_NODELAY` |
| 13 | Zero-copy and network security basics | The 4 copies and 4 context switches of a `read`/`write` loop, `sendfile` with scatter-gather DMA (Kafka, Nginx), why TLS breaks it unless kernel TLS is used; stateful firewalls and conntrack, SYN floods and SYN cookies |
| 14 | Below the JVM: `perf`, eBPF and NUMA | `perf stat` and `perf record` for CPU counters and stacks, why async-profiler builds on `perf_events`, off-CPU time (waiting on locks, disk and the network) that on-CPU flame graphs miss, eBPF tools (`bpftrace` one-liners, `biolatency`, `tcpretrans`) as safe probes inside the kernel, NUMA nodes and why a large heap can slow down across CPU sockets |
| C4 | **Build checkpoint** (60 min) | Two kernel experiments, each predicted first: overflow the accept queue of a slow-accepting Java server and watch it with `ss -lnt` and `nstat`; measure the Nagle stall with a write-write-read client and fix it with `TCP_NODELAY`; the stretch goal: `transferTo` vs a copy loop under `strace` |

</div>

</details>

**Resources**

- **Primary:** [Java Performance, 2nd edition (Scott Oaks, 2020)](https://www.oreilly.com/library/view/java-performance-2nd/9781492056102/)
- Method: [The USE Method](https://www.brendangregg.com/usemethod.html) and [Linux Performance](https://www.brendangregg.com/linuxperf.html) (Brendan Gregg), [The RED Method](https://grafana.com/blog/2018/08/02/the-red-method-how-to-instrument-your-services/) (Grafana), [Little's law](https://en.wikipedia.org/wiki/Little%27s_law), and [The Tail at Scale](https://research.google/pubs/the-tail-at-scale/) (Dean and Barroso, 2013).
- Load testing: [Gatling](https://docs.gatling.io/), which has a Java SDK, or [Grafana k6](https://grafana.com/docs/k6/latest/), scripted in JavaScript.
- Dev.java: [The Core JDK Tools](https://dev.java/learn/jvm/core-tools/) and [JFR, Monitoring and Troubleshooting](https://dev.java/learn/jvm/monitoring-troubleshooting/)
- [async-profiler](https://github.com/async-profiler/async-profiler): the standard low-overhead profiler for Java.
- [Eclipse Mission Control](https://adoptium.net/jmc): the free GUI for analyzing Flight Recorder files.
- Below the JVM: [perf examples (Brendan Gregg)](https://www.brendangregg.com/perf.html), [bpftrace](https://github.com/bpftrace/bpftrace) and [BPF Performance Tools](https://www.brendangregg.com/bpf-performance-tools-book.html).
- For Lessons 11 to 13, the [networking resources](#networking-resources).

**On Synapse**

- [Capacity & Autoscaling](/synapse/system-design-from-first-principles/production-engineering/capacity-and-autoscaling) (System Design)

**Build:** size your capstone's thread and connection pools with Little's Law. Load-test it at a target arrival rate, record with Flight Recorder, and fix the top hotspot.

### U38 Transactions and production databases

★ Expert unit. You learn what happens when many transactions touch the same rows, and how to change a busy database without downtime.

<details>
<summary><strong>Lesson plan:</strong> 11 lessons and 4 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Isolation levels and anomalies | Building on U23, Lesson 7: dirty reads, non-repeatable reads, phantoms and lost updates; the SQL levels vs what PostgreSQL provides (read committed, repeatable read as snapshot isolation, serializable as SSI) |
| 2 | Write skew | The two on-call doctors under snapshot isolation (**prove it**), preventing it with `SELECT … FOR UPDATE` or with `SERIALIZABLE` and retries on serialization failures. **Compare**; **Bug hunt** |
| 3 | Locks and deadlocks | Strict two-phase locking, PostgreSQL's row locks (`FOR UPDATE`, `FOR SHARE`, `NOWAIT`, `SKIP LOCKED` for job queues), InnoDB's gap and next-key locks against phantoms, wait-for graphs and the deadlock detector, optimistic vs pessimistic locking (`@Version` again) |
| C1 | **Build checkpoint** (60 min) | Reproduce write skew in two `psql` terminals and fix it both ways, with a Java retry loop for serialization failures and your own concurrent test; reproduce a deadlock in two terminals and read it in the server log |
| 4 | MVCC | Row versions with `xmin` and `xmax`, snapshots and visibility rules, readers never blocking writers, InnoDB's undo logs by comparison, HOT updates |
| 5 | The hidden costs of MVCC | Dead tuples and bloat, autovacuum and per-table tuning, idle-in-transaction sessions that stall vacuum, transaction ID wraparound and freezing, reclaiming space with `VACUUM FULL` (locks the table) vs `REPACK (CONCURRENTLY)` (PostgreSQL 19), the views that reveal all of it |
| 6 | Crash recovery | The write-ahead log before the data pages (steal, no-force), checkpoints, ARIES's analysis, redo and undo, a crash just after vs just before `COMMIT`, InnoDB's redo and undo logs vs PostgreSQL's redo-only WAL, `synchronous_commit` |
| C2 | **Build checkpoint** (60 min) | Create bloat, watch the dead tuples grow while an idle-in-transaction session blocks vacuum, release it and vacuum; then measure insert throughput with `synchronous_commit` on and off, against your prediction |
| 7 | OLTP vs OLAP | Why `SUM` over 500 million rows hurts an OLTP database, row vs column layout, compression (run-length, dictionary), zone maps, vectorized execution, where analytics should run |
| 8 | Connections, pooling and partitioning | A process per PostgreSQL connection, pool-sizing rules and Little's Law, HikariCP and statement timeouts, PgBouncer's session vs transaction pooling, declarative partitioning and partition pruning, dropping a partition instead of a huge `DELETE` |
| 9 | Read replicas and indexing revisited | Read replicas, routing reads, lag and read-your-writes; composite, covering and partial indexes with `EXPLAIN ANALYZE` again (**try first**: a review of U24-U25); when a NoSQL store fits better comes in U39A, Lesson 9 |
| C3 | **Build checkpoint** (60 min) | Partition the aggregator's posts by month, show partition pruning in a plan and drop an old partition; size the pool with Little's Law and run PgBouncer in transaction mode in Compose |
| 10 | Zero-downtime schema changes | Which `ALTER TABLE`s rewrite the table, `ACCESS EXCLUSIVE` even for fast ones, lock-queue starvation (a long query, a quick `ALTER` and 500 `SELECT`s freeze the site), `lock_timeout` with retries, `CREATE INDEX CONCURRENTLY`, expand and contract, `NOT VALID` constraints |
| 11 | A live database incident | An outage combining a migration's lock queue, pool exhaustion or bloat, diagnosed with `pg_stat_activity`, `pg_locks` and `pg_blocking_pids`, and resolved without losing data (**try first**) |
| C4 | **Build checkpoint** (60 min) | A zero-downtime migration on the capstone by expand and contract (dual writes, a batched backfill, a concurrent index, `lock_timeout`), with a load test running throughout and no failed requests |

</div>

</details>

**Resources**

- **Primary:** [Use The Index, Luke](https://use-the-index-luke.com/) and the [PostgreSQL documentation](https://www.postgresql.org/docs/current/tutorial.html), especially [Multicolumn Indexes](https://www.postgresql.org/docs/current/indexes-multicolumn.html), which covers skip scans
- [Vlad Mihalcea's Hibernate tutorials](https://vladmihalcea.com/tutorials/hibernate/) for transactions and locking through JPA

**On Synapse**

- [Isolation Levels](/synapse/programming-languages/sql/transactions-and-concurrency/isolation-levels) (SQL)
- [Transactions & Isolation](/synapse/system-design-from-first-principles/distributed-data/transactions-and-isolation) (System Design)
- [MVCC and Locking](/synapse/programming-languages/sql/transactions-and-concurrency/mvcc-and-locking) (SQL)
- [PostgreSQL](/synapse/system-design-from-first-principles/key-technologies/postgresql) (System Design)
- [Scaling Reads](/synapse/system-design-from-first-principles/patterns/scaling-reads) (System Design)

**Build:** reproduce write skew and a deadlock, then run a schema change on your capstone under load with no failed requests.

### U39A Distributed data and consensus

★ Expert unit. You learn what goes wrong when data lives on many machines, and the designs that cope with it: sharding, replication, quorums and consensus.

<details>
<summary><strong>Lesson plan:</strong> 9 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Why distributed systems are hard | Partial failure, messages lost, delayed or duplicated, timeouts that can't tell slow from dead, failure detectors |
| 2 | Horizontal sharding | Range vs hash sharding, hot shards (a celebrity, monotonic timestamps), resharding, cross-shard queries, local vs global secondary indexes |
| 3 | Consistent hashing | Why `hash(key) % N` moves most keys when N changes (compute the share when a 5th node joins), the hash ring, virtual nodes for balance, replicas placed on the ring |
| C1 | **Build checkpoint** (60 min) | Three instances of your key-value store behind a small router that shards keys by consistent hashing with virtual nodes; add a fourth and measure how many keys move vs `hash(key) % N`, with your own tests |
| 4 | Time and order | Clock skew and NTP, why wall-clock order lies (last-write-wins again), Lamport clocks, vector clocks for spotting concurrent writes, hybrid logical clocks |
| 5 | Replication and consistency models | Leader-follower, multi-leader and leaderless replication; linearizable, sequential, causal and eventual consistency; CAP (partitions aren't optional) and PACELC |
| 6 | Leaderless quorums | R + W > N with N = 5, W = 3 and R = 2 (**prove it**), sloppy quorums and hinted handoff, read repair and anti-entropy, why R + W > N alone isn't linearizable |
| C2 | **Build checkpoint** (60 min) | Replicate each key to N nodes on the ring with configurable W and R, versions to pick the newest value, and read repair; kill a node and show which R and W choices still work, with your own tests |
| 7 | Raft | Why consensus, leader election with terms and randomized timeouts, log replication and the commit index, the election restriction that keeps it safe |
| 8 | LSM trees | The memtable, the write-ahead log and immutable SSTables, flushing and compaction (size-tiered vs leveled), Bloom filters on the read path, read, write and space amplification vs B+ trees |
| 9 | Choosing a data store | Relational, key-value, wide-column, document, object, search and graph stores, choosing by access pattern, consistency and scale, when NoSQL fits better; the engine and shard key for a ledger, IoT time series and global user profiles (**try first**) |
| C3 | **Build checkpoint** (60 min) | An LSM engine for the key-value store: a sorted memtable flushed to immutable SSTable files, reads from newest to oldest, a Bloom filter per SSTable, with your own tests (compaction is the stretch goal) |

</div>

</details>

Implementing the Raft algorithm in Java is an excellent optional exercise.

**Resources**

- **Primary:** [Designing Data-Intensive Applications (Martin Kleppmann)](https://dataintensive.net/): the most important book for backend engineers aiming at senior and above. Read the [2nd edition (Kleppmann and Riccomini, March 2026)](https://martin.kleppmann.com/2026/03/24/designing-data-intensive-applications-2e.html).
- [MIT 6.5840 Distributed Systems (Spring 2026)](https://pdos.csail.mit.edu/6.824/): lectures and classic papers. Its labs are in Go.
- [Time, Clocks, and the Ordering of Events (Lamport, 1978)](https://lamport.azurewebsites.net/pubs/time-clocks.pdf): the paper behind Lamport clocks.
- [Dynamo: Amazon's Highly Available Key-value Store (2007)](https://www.allthingsdistributed.com/2007/10/amazons_dynamo.html): the paper behind leaderless replication, gossip and Merkle-tree anti-entropy.

**On Synapse**

- [Sharding & Consistent Hashing](/synapse/system-design-from-first-principles/distributed-data/sharding-and-consistent-hashing) (System Design)
- [Scaling Writes](/synapse/system-design-from-first-principles/patterns/scaling-writes) (System Design)
- [Faults, Clocks & Time](/synapse/system-design-from-first-principles/distributed-data/faults-clocks-and-time) (System Design)
- [Replication](/synapse/system-design-from-first-principles/distributed-data/replication) (System Design)
- [Linearizability & Ordering](/synapse/system-design-from-first-principles/distributed-data/linearizability-and-ordering) (System Design)
- [CAP & PACELC, Honestly](/synapse/system-design-from-first-principles/distributed-data/cap-and-pacelc-honestly) (System Design)
- [Consensus & Coordination](/synapse/system-design-from-first-principles/distributed-data/consensus-and-coordination) (System Design)

**Build**

- Shard and replicate your key-value store.
- Give the store an LSM engine: a sorted table in memory, flushed to files that never change.

**Done when:** you can say whether reads are strongly consistent with N = 5, W = 3 and R = 2, and show the quorum math.

### U39B Data in motion: events, transactions and pipelines

★ Expert unit. You learn to move data between systems without losing or repeating it: events, rate limits, distributed transactions, stream processing and change data capture. The lesson numbers continue from U39A.

<details>
<summary><strong>Lesson plan:</strong> 8 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 10 | Kafka internals, revisited | Ordering within a partition, consumer groups and rebalancing, offsets and the double charge, dead-letter topics as an application pattern, idempotent consumers, idempotent producers and transactions (**try first**: a review of U30) |
| 11 | Distributed rate limiting | Token bucket vs leaky bucket vs sliding-window log and counter, the race between `INCR` and `EXPIRE`, atomic Lua scripts in Redis. **Compare**; **Bug hunt** |
| 12 | Timeouts, retries and idempotency keys | Timeout budgets and deadline propagation, retries with backoff and jitter, idempotency keys that make a retried `POST` safe |
| 13 | Distributed transactions | Why two-phase commit blocks, sagas (orchestration vs choreography, compensating actions), the transactional outbox and change data capture |
| C4 | **Build checkpoint** (60 min) | A sliding-window or token-bucket rate limiter in Redis with a Lua script, and idempotency keys on the capstone's booking `POST`, both proven by your own concurrent tests |
| 14 | Modeling for key-value and wide-column stores | Query-first design (list the access patterns before the tables), partition keys and sort (clustering) keys, single-table design in DynamoDB, local vs global secondary indexes, denormalizing on purpose, item and partition size limits, hot partitions and write sharding |
| 15 | Batch and stream processing | Batch vs stream, MapReduce's idea and Spark's place, Kafka Streams (streams vs tables, stateful operations and state stores), event time vs processing time, tumbling, hopping and session windows, watermarks and late events, exactly-once processing inside Kafka, where Flink fits |
| C5 | **Build checkpoint** (60 min) | A DynamoDB Local table designed for five given access patterns, with your own tests for each query; then a Kafka Streams job that counts the capstone's bookings per show in 1-minute windows, tested with `TopologyTestDriver` |
| 16 | Change data capture | Reading the database's log instead of dual writes (PostgreSQL logical replication), Debezium on Kafka Connect, the outbox pattern delivered by CDC, initial snapshots and backfills, keeping a search index or cache in sync, schema changes flowing downstream |
| 17 | Gossip, Merkle trees and real systems | Gossip for membership and failure detection (phi accrual), Merkle trees for finding which keys differ between replicas, then three case studies traced through the unit's ideas: Dynamo, Cassandra, and Spanner (TrueTime and commit wait) |
| C6 | **Build checkpoint** (60 min) | Debezium streams the capstone's outbox table into Kafka and the notification service consumes it, with the old dual write removed; your own end-to-end test with Testcontainers (a Merkle-tree comparison of two key-value store replicas is the stretch goal) |

</div>

</details>

Circuit breakers, bulkheads and load shedding come in [U40](#u40-resilience-and-observability).

When you study Lesson 15, also compare the **Lambda architecture** (a stream job plus a separate batch job) with the **Kappa architecture** (one stream job for everything), and learn how teams check streaming results against a batch job.

**Resources for events and transactions**

- **Primary:** Designing Data-Intensive Applications, from [U39A](#u39a-distributed-data-and-consensus).
- [Release It!, 2nd edition (Michael Nygard)](https://pragprog.com/titles/mnee2/release-it-second-edition/): stability patterns and anti-patterns from real outages.
- NoSQL modeling: [The DynamoDB Book (Alex DeBrie)](https://www.dynamodbbook.com/) and [DynamoDB Local](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DynamoDBLocal.html) for practicing without an AWS bill.

**Resources for data pipelines**

- **Primary:** [Kafka Streams documentation](https://kafka.apache.org/documentation/streams/), with Kafka Streams 101 from the [Confluent Developer courses](https://developer.confluent.io/courses/).
- [Debezium documentation](https://debezium.io/documentation/): the PostgreSQL connector and the outbox event router.
- [Streaming Systems (Akidau, Chernyak and Lax, 2018)](https://www.oreilly.com/library/view/streaming-systems/9781491983867/): the book on event time, windows and watermarks.
- [Apache Flink documentation](https://nightlies.apache.org/flink/flink-docs-stable/), to judge when Flink fits better than Kafka Streams.
- Designing Data-Intensive Applications: the chapters on batch and stream processing.
- [Spring Batch reference](https://docs.spring.io/spring-batch/reference/): the chunk model, restarting failed jobs and testing them. You meet Spring Batch first in U30.

**On Synapse**

- [Design a Rate Limiter](/synapse/system-design-from-first-principles/case-studies/rate-limiter) (System Design)
- [Distributed Transactions](/synapse/system-design-from-first-principles/distributed-data/distributed-transactions) (System Design)

**Build**

- A Redis rate limiter with a Lua script, and idempotency keys for your capstone's bookings.
- Count your capstone's bookings per show in 1-minute windows with Kafka Streams, tested with `TopologyTestDriver`.
- Replace a dual write (writing the same change to two systems) with Debezium streaming an outbox table into Kafka.

**Done when:** you can show two ways that a crash can leave the database and Kafka disagreeing, and how an outbox read by change data capture closes both.

### U40 Resilience and observability

★ Expert unit. You learn to keep a system running when its parts fail, and to see what is happening inside it.

<details>
<summary><strong>Lesson plan:</strong> 10 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Cascading failures and retry storms | How one slow dependency exhausts threads upstream, retry amplification across layers, exponential backoff with full jitter, retry budgets |
| 2 | Circuit breakers, bulkheads and load shedding | Breaker states (closed, open, half-open) with Resilience4j, next to the retries and concurrency limits built into Spring Framework 7 (which has no circuit breaker), bulkheads with separate pools or semaphores, load shedding and backpressure (503 with `Retry-After`, priorities), graceful degradation |
| 3 | Distributed locks and fencing tokens | Leases, Redis `SET NX PX` and Redlock, a client holding a lock through a 15-second GC pause (**prove it**), monotonic fencing tokens checked by the storage, when you need a consensus system instead. **Bug hunt** |
| 4 | Unique IDs at scale | UUIDv4 vs UUIDv7, Snowflake IDs (timestamp, machine, sequence), clocks moving backwards. **Compare** |
| C1 | **Build checkpoint** (60 min) | Nginx, two API instances, Redis, PostgreSQL and Kafka in Compose; kill one API instance under load and watch the failover, then add a timeout, a retry with jitter and a circuit breaker to one downstream call, with your own fault-injection test |
| 5 | Specialized indexes | Inverted indexes (tokens, posting lists, ranking) behind Elasticsearch, why `lat BETWEEN … AND lon BETWEEN …` on a B-tree scales badly, geohashes, quadtrees, S2 cells and H3 hexagons |
| 10 | A search engine in practice | OpenSearch in Docker Compose; mappings and analyzers, `match` vs `term` queries, BM25 ranking, filters and facets, near-real-time refresh; the database stays the source of truth and the index can be rebuilt from it (with aliases, so that readers never notice); when PostgreSQL's full-text search is enough. Exercise: index 10,000 posts and compare five searches with PostgreSQL's. **Compare** |
| 6 | Logs, metrics and traces | Structured logs with correlation IDs, counters, gauges and histograms (percentiles, cardinality traps), Micrometer with Prometheus and Grafana, distributed tracing (trace and span IDs, W3C `traceparent`), the OpenTelemetry Java agent |
| 7 | SLIs, SLOs and error budgets | Choosing SLIs, SLO math (99.9% is about 43 minutes a month), error budgets and their policies, burn-rate alerts, alerting on symptoms rather than causes |
| C2 | **Build checkpoint** (60 min) | Traces across the capstone's services (API, Kafka, worker) with the OpenTelemetry agent, Micrometer metrics in Prometheus, and a Grafana dashboard for an availability SLO and a p99 latency SLO with their error budgets |
| 8 | Safe delivery | CI/CD pipelines and promoting one artifact, blue-green vs canary vs rolling deployments, automatic rollback on SLO burn, feature flags again |
| 9 | Incidents | On-call and severity levels, incident command (commander, operations, communications), mitigating before the root cause, blameless postmortems (timeline, impact, causes, action items), game days |
| C3 | **Build checkpoint** (60 min) | A game day on the capstone: break a dependency, follow the dashboard and the alerts, mitigate, then write the blameless postmortem |

</div>

</details>

**Resources**

- **Primary:** [Google SRE books](https://sre.google/books/): *Site Reliability Engineering* and *The Site Reliability Workbook* are free to read online.
- [OpenTelemetry for Java](https://opentelemetry.io/docs/languages/java/), [Micrometer](https://docs.micrometer.io/micrometer/reference/), [Prometheus overview](https://prometheus.io/docs/introduction/overview/)
- [Release It!, 2nd edition (Michael Nygard)](https://pragprog.com/titles/mnee2/release-it-second-edition/) for the stability patterns
- [OpenSearch quickstart](https://docs.opensearch.org/latest/getting-started/quickstart/): a local search engine in Docker, for Lesson 10

**On Synapse**

- [Resilience & Incident Response](/synapse/system-design-from-first-principles/production-engineering/resilience-and-incidents) (System Design)
- [Observability](/synapse/system-design-from-first-principles/production-engineering/observability) (System Design)
- [Deployment Strategies](/synapse/system-design-from-first-principles/production-engineering/deployment-strategies) (System Design)

**Build:** add traces, metrics and a dashboard for your reliability targets (SLOs) to your capstone. Then run a game day: break a dependency on purpose, fix it, and write the postmortem.

### U41 Cloud, Kubernetes and infrastructure as code

★ Expert unit. You learn to run JVM services on Kubernetes, to deploy without dropping requests, and to describe your cloud setup as code.

<details>
<summary><strong>Lesson plan:</strong> 13 lessons and 4 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Kubernetes essentials | Pods, Deployments and ReplicaSets, Services, Ingress, ConfigMaps and Secrets, labels and selectors; what happens on `kubectl apply` (API server, etcd, scheduler, kubelet, container runtime); kind for a local cluster |
| 2 | The JVM on Kubernetes | Requests vs limits, CPU throttling under a quota, an OOM kill vs Java's `OutOfMemoryError`, heap and thread pools sized from container limits (`MaxRAMPercentage`), the collector Java 25 picks in a small pod |
| 3 | Probes for a slow-warming JVM | Liveness vs readiness vs startup probes, Spring Boot's probe endpoints, an aggressive liveness probe turning a slow start into a restart loop (**prove it**), diagnosing a restarting Pod from `kubectl describe`. **Bug hunt** |
| C1 | **Build checkpoint** (60 min) | Deploy the capstone to kind with your own manifests: Deployments, Services, Ingress, ConfigMaps and Secrets, requests and limits, and probes tuned for the JVM's warm-up |
| 4 | Zero-downtime deploys | Rolling-update settings (`maxSurge`, `maxUnavailable`), SIGTERM and Spring Boot's graceful shutdown, a `preStop` delay, connection draining, the Horizontal Pod Autoscaler; "0.5% of requests fail with a 502 during every deploy" |
| 5 | Load balancers: L4 vs L7 | Forwarding packets vs terminating connections, direct server return, TLS termination, HTTP routing, connection pools to backends, health checks; Kubernetes Services vs Ingress. **Compare** |
| C2 | **Build checkpoint** (60 min) | Prove a rolling update drops no requests while a load test runs, with graceful shutdown and a `preStop` delay; add an autoscaler and watch it scale under load |
| 6 | BGP and anycast | Autonomous systems, BGP path selection by AS path, route leaks and hijacks behind global outages, anycast routing users to the nearest edge |
| 7 | MTU, MSS and path MTU discovery | MTU and fragmentation, the DF bit, MSS clamping, ICMP type 3 code 4, why a tunnel plus blocked ICMP lets pings and handshakes work while large responses hang |
| 8 | A live `tcpdump` incident | Two synthetic packet captures from broken servers, revealed step by step, each diagnosed from exact flags (**try first**) |
| C3 | **Build checkpoint** (60 min) | An MTU blackhole in Linux network namespaces (an AI agent can write the setup script): capture it with `tcpdump`, name the cause from the flags, and fix it with MSS clamping |
| 9 | Cloud networking | Regions and availability zones, a VPC with public and private subnets, route tables, internet and NAT gateways, security groups |
| 10 | Identity and managed services | IAM users, roles and policies, least privilege, roles instead of long-lived keys, managed databases and queues vs running your own |
| 11 | Infrastructure as code | Terraform or OpenTofu providers, resources, variables and outputs, state (remote, locked, and full of secrets), `plan` vs `apply`, modules, drift and import, reviewing a plan |
| 12 | The wider landscape | The Twelve-Factor App as a checklist for your capstone, serverless functions (cold starts, SnapStart for Java), service meshes (sidecar or ambient proxies adding mTLS, retries and telemetry), and when each is worth its complexity |
| 13 | Traffic at the edge | API gateways (routing, authentication, rate limits) vs Ingress vs the Kubernetes Gateway API, service discovery (Kubernetes DNS, client-side vs server-side discovery), DDoS protection and web application firewalls at the edge, Helm charts and GitOps with Argo CD or Flux in one picture |
| C4 | **Build checkpoint** (60 min) | Terraform (or OpenTofu) for a VPC with public and private subnets and a managed PostgreSQL database, with the reviewed `plan` in your notes; applying it is optional: only with a billing alarm set, and destroy it afterwards |

</div>

</details>

**Resources**

- **Primary:** [Learn Kubernetes Basics](https://kubernetes.io/docs/tutorials/kubernetes-basics/) (official) or [boot.dev Learn Kubernetes](https://www.boot.dev/courses/learn-kubernetes) (about 24 hours, 72 lessons), then [kind](https://kind.sigs.k8s.io/) to run a cluster locally in Docker.
- Kubernetes docs:
  - [Configure liveness, readiness and startup probes](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/)
  - [Resource management for Pods and containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/)
  - [Horizontal Pod Autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/)
- [Spring Boot: Graceful shutdown](https://docs.spring.io/spring-boot/reference/web/graceful-shutdown.html): on by default; existing requests finish within a timeout.
- Cloud networking: [What is Amazon VPC?](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html) and [Security groups](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html).
- Infrastructure as code: [Terraform tutorials](https://developer.hashicorp.com/terraform/tutorials) (start with the AWS or Docker collection) or [OpenTofu docs](https://opentofu.org/docs/), the open-source, Linux Foundation-hosted alternative.
- Traffic at the edge: [Kubernetes Gateway API](https://gateway-api.sigs.k8s.io/), [DNS for Services and Pods](https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/), [What is a DDoS attack? (Cloudflare)](https://www.cloudflare.com/learning/ddos/what-is-a-ddos-attack/), [Helm](https://helm.sh/docs/) and [Argo CD](https://argo-cd.readthedocs.io/).
- Good to know, so you can judge when each is worth its complexity:
  - [The Twelve-Factor App](https://12factor.net/)
  - [AWS Lambda SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html)
  - [Istio: what a service mesh is](https://istio.io/latest/about/service-mesh/)
- For Lessons 5 to 8, the [networking resources](#networking-resources).

**On Synapse**

- [Load Balancing & Gateways](/synapse/system-design-from-first-principles/building-blocks/load-balancing-and-gateways) (System Design)
- [Service Discovery & Mesh](/synapse/system-design-from-first-principles/production-engineering/service-discovery-and-mesh) (System Design)
- [Capacity & Autoscaling](/synapse/system-design-from-first-principles/production-engineering/capacity-and-autoscaling) (System Design)

**Build**

- Deploy your capstone to a local kind cluster with tuned probes, requests and limits. Prove that a rolling update drops no requests under load.
- Write Terraform for a VPC (a private network in the cloud) with public and private subnets and a managed PostgreSQL database, and review the `plan`. Only apply it with a billing alarm set, and destroy it afterwards.

### U42 Code review, refactoring and open source

You learn to give reviews that teach, to change old code safely, and to contribute to a project you didn't write.

<details>
<summary><strong>Lesson plan:</strong> 8 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Reviewing code | What to check and in which order (the problem, correctness, tests, production risk, then design and readability), blocking issues vs nits, comments that are specific, kind and actionable; a 60-line pull-request diff with 5 planted problems, reviewed by you before you read any answer. **Bug hunt** |
| 2 | Being reviewable | Small focused changes, descriptions that explain why, reviewing your own change first, answering review without defensiveness |
| 3 | Reading code you didn't write | Entry points, tests as documentation, `git log -p`, `git blame` and `git log -S`, tracing a request with the debugger, mapping an unfamiliar codebase |
| C1 | **Build checkpoint** (60 min) | Review three merged pull requests in a large Java project (Spring Boot, Testcontainers or jOOQ, for example) before reading the maintainers' comments, then compare what you caught |
| 4 | Legacy code | Michael Feathers' definition (code without tests), characterization tests that pin the current behavior (**prove it**), golden-master tests, seams, sprout and wrap |
| 5 | Refactoring safely | Small behavior-preserving steps from Fowler's catalog, automated IDE refactorings, a commit per step, parallel change (expand, migrate, contract) inside code, branch by abstraction. **Compare** |
| 6 | Static analysis and clean boundaries | Error Prone and SpotBugs, formatting checked in CI, baselining old warnings, clean module boundaries |
| C2 | **Build checkpoint** (60 min) | The Gilded Rose kata: characterization tests first, then a refactor in small commits, then the "Conjured" items feature; add Error Prone to one of your builds and fix or justify each finding |
| 7 | Effective Java in review | The items reviewers raise most: creating objects, `equals` and `hashCode`, minimizing mutability, composition over inheritance, generics, enums, lambdas and streams, exceptions, concurrency, the dangers of serialization (**try first**: a review); read the whole book alongside this unit |
| 8 | Contributing to open source | Choosing a project and a good first issue, the contribution guide, building locally, a pull request maintainers want to merge, working through review |
| C3 | **Build checkpoint** (60 min, then follow-ups) | An open-source pull request from a good first issue: built locally, submitted, and every review round answered (a merge is the goal, but not in your control) |

</div>

</details>

**Resources**

- [Effective Java, 3rd edition](https://www.informit.com/store/effective-java-9780134685991), now read cover to cover, a chapter at a time, and [Refactoring Guru](https://refactoring.guru/design-patterns/java).
- [Google Engineering Practices: code review](https://google.github.io/eng-practices/review/): guides for reviewers and for authors.
- [Working Effectively with Legacy Code (Michael Feathers, 2004)](https://www.oreilly.com/library/view/working-effectively-with/0131177052/) and the [Refactoring catalog (Martin Fowler)](https://refactoring.com/).
- [Gilded Rose Refactoring Kata (Emily Bache)](https://github.com/emilybache/GildedRose-Refactoring-Kata): a tangled class to practice characterization tests and refactoring, with Java versions.
- [Error Prone](https://errorprone.info/): Google's compile-time bug finder for Java.
- [GitHub Docs: Finding ways to contribute to open source](https://docs.github.com/en/get-started/exploring-projects-on-github/finding-ways-to-contribute-to-open-source-on-github)

**On Synapse**

- [Software Design Principles](/synapse/low-level-design/basics/design-principles) (Low Level Design)
- [SOLID Principles](/synapse/low-level-design/solid-principles/solid-principles) (Low Level Design)

**Build:** review three merged pull requests in a large Java project before you read the maintainers' comments, then compare. Refactor the Gilded Rose kata behind characterization tests, which pin down what the code does today. Then get one pull request merged in an open-source Java project.

### U43 Architecture and API evolution

★ Expert unit. You learn to choose service boundaries, and to change an API without breaking the people who use it. Each lesson starts from a dilemma: decide what you would do before you read on.

<details>
<summary><strong>Lesson plan:</strong> 8 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Architecture as trade-offs | Architecture characteristics (scalability, availability, deployability, cost, simplicity), trade-off analysis, ADRs (context, options, decision, consequences, reversibility) |
| 2 | Boundaries and strategic DDD | Coupling and cohesion, ubiquitous language, bounded contexts, context maps (customer-supplier, conformist, shared kernel, anti-corruption layer), boundaries from the business rather than the tables, aggregates again |
| 3 | Modular monolith vs microservices | What microservices buy and what they cost, the distributed monolith, monolith first, a modular monolith with module APIs and no shared tables, hexagonal architecture at module level, ArchUnit and Spring Modulith |
| C1 | **Build checkpoint** (60 min) | An ADR for your capstone: a modular monolith or microservices; one of its rules enforced by an ArchUnit test |
| 4 | API styles | REST, gRPC (Protobuf, HTTP/2, streaming, deadlines), GraphQL (schemas, resolvers, N+1 and DataLoader, caching problems) and asynchronous events, and what each is good at. **Compare** |
| 5 | Evolving HTTP APIs | Source, wire and semantic compatibility, additive changes, tolerant readers, renames by expand and contract, versioning, deprecation and sunset headers, consumer contracts again |
| 6 | Evolving schemas | Protobuf's rules (field numbers, `reserved`, unknown fields; **prove it**), Avro's writer and reader schemas and defaults, a schema registry's compatibility modes; classifying six proposed changes as safe, breaking, or safe only with a migration. **Bug hunt**: a reused field number |
| C2 | **Build checkpoint** (60 min) | Evolve your API and one event schema without breaking an existing client: add a field, rename one by expand and contract, deprecate an endpoint, with a compatibility check in CI |
| 7 | Production API details | Idempotency keys, cursor pagination with a stable order, consistent Problem Details, rate-limit headers, ETags and conditional updates |
| 8 | Governance that scales | Fitness functions in CI, API review checklists, schema-compatibility gates, RFCs and ownership, governance without theater |
| C3 | **Build checkpoint** (60 min) | Compare REST, gRPC and GraphQL for one capstone endpoint: build the gRPC version with your own tests, judge GraphQL on paper (Spring for GraphQL is the stretch goal), measure payload size and latency, and record the decision as an ADR |

</div>

</details>

**Resources**

- **Primary:** [Learning Domain-Driven Design (Vlad Khononov, 2021)](https://www.oreilly.com/library/view/learning-domain-driven-design/9781098100124/)
- [Fundamentals of Software Architecture, 2nd edition (Richards and Ford, 2025)](https://www.oreilly.com/library/view/fundamentals-of-software/9781098175504/)
- [Building Microservices, 2nd edition (Sam Newman, 2021)](https://www.oreilly.com/library/view/building-microservices-2nd/9781492034018/) and [Monolith First (Martin Fowler)](https://martinfowler.com/bliki/MonolithFirst.html)
- Boundaries in code: [ArchUnit](https://www.archunit.org/) and [Spring Modulith](https://spring.io/projects/spring-modulith)
- API evolution:
  - [AIP-180: Backwards compatibility](https://google.aip.dev/180) (Google)
  - [Protobuf: updating a message type](https://protobuf.dev/programming-guides/proto3/)
  - [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457)
  - [Stripe: idempotent requests](https://docs.stripe.com/api/idempotent_requests), a real-world design
- [GraphQL: Learn](https://graphql.org/learn/), so you can judge when GraphQL fits

**On Synapse**

- [Thinking in Trade-offs](/synapse/system-design-from-first-principles/foundations/thinking-in-tradeoffs) (System Design)
- [Service Architecture: Monoliths to Microservices](/synapse/system-design-from-first-principles/production-engineering/service-architecture) (System Design)
- [API Design](/synapse/system-design-from-first-principles/foundations/api-design) (System Design)
- [Encoding & Schema Evolution](/synapse/system-design-from-first-principles/data-foundations/encoding-and-evolution) (System Design)

**Build:** write an ADR on whether your capstone should be a modular monolith or microservices, and enforce one of its rules with ArchUnit. Then evolve your API and one event schema without breaking an existing client, with a compatibility check in CI.

[↑ Back to the path at a glance](#the-path-at-a-glance)

---

## Phase 3: Staff engineer (U44-U46)

Staff is the shift from solving problems well to choosing which problems get solved, across several teams. Writing code becomes one tool among many. The main skills are design at scale, writing and influence.

No course makes you Staff. Learn from people who have done the job, then practice on real cross-team problems at work.

Will Larson's *Staff Engineer* describes four common shapes of the role. Pick the one that fits you and your company:

- **Tech Lead:** guides one team's execution.
- **Architect:** owns direction for a critical area.
- **Solver:** parachutes into hard problems.
- **Right Hand:** extends a senior leader's reach.

**Practice at work**

- Write one design doc per quarter that gets reviewed across teams
- Lead a cross-team migration or platform initiative
- Run or join architecture reviews and incident postmortems
- Mentor at least two engineers through a promotion
- Keep your brag doc current, with impact stated in business terms

### U44 System design at Staff level

★ Expert unit. You learn a repeatable way to design large systems, then use it on 15 of them.

<details>
<summary><strong>Lesson plan:</strong> 9 lessons and 5 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | A repeatable method at Staff level | Requirements and non-functional goals, estimates, APIs, the data model, a high-level design, deep dives and trade-offs; driving an interview vs leading a design review; the building blocks (load balancers, caches, CDNs, queues, databases, search, object storage) and scale patterns from U30, U39A and U39B (sharding, replication, consistent hashing, rate limiting) in a quick drill (**try first**) |
| 2 | CQRS and event sourcing | Separate write and read models, projections, an event store, replay and snapshots, when they pay off and what they cost. **Compare**: CQRS vs plain CRUD |
| 3 | Multi-region and disaster recovery | Active-passive vs active-active, replicating data across regions, RPO and RTO, recovery tiers (backup and restore, pilot light, warm standby, multi-site), testing failover |
| C1 | **Design checkpoint** (60 min each) | Designs 1-2 on paper, a URL shortener and a rate limiter, each compared with a real company's engineering write-up |
| 4 | Capacity, SLOs and cost | Capacity planning, SLOs and error budgets again, what drives cloud cost (compute, storage, egress, managed services), cost per request or per user, cost-aware design |
| 5 | Large migrations | The strangler fig, dual writes and how they fail (change data capture instead), backfills, feature flags, shadow traffic, safe rollbacks. **Bug hunt**: find the flaw in a migration plan |
| C2 | **Design checkpoint** (60 min each) | Designs 3-4 on paper, notifications and payments, each compared with a real company's write-up |
| 6 | Mock: global chat | Predict your score and check that you know the building blocks, then work through a full design with three crises added along the way; score yourself before you read any feedback (**try first**) |
| 7 | Mock: news feed with chaos | A full design in the same form, discovering the hybrid fan-out (**prove it**), then three sudden failures; score yourself before you read any feedback (**try first**) |
| C3 | **Design checkpoint** (60 min each) | Designs 5-6 on paper, chat and the news feed, refined from the mocks and compared with real companies' write-ups |
| 8 | Data-intensive designs | Counting at scale: ingest, aggregate in a stream, serve from a store built for reads, reconcile with a batch job; exactly-once counting, late events, probabilistic counts (U30) and approximate vs exact top-K; worked through ad-click aggregation (**try first**, after a check of the building blocks) |
| C4 | **Design checkpoint** (60 min each) | Designs 7-10 on paper: ad-click aggregation, top-K trending, a metrics and logging pipeline, and typeahead, each compared with a real company's write-up |
| 9 | Infrastructure and LLM-backed designs | Designing the platform itself: a Dynamo-style key-value store, a distributed job scheduler, a web crawler (politeness, deduplication, the URL frontier); then an LLM-backed service: retrieval at scale, model serving (GPU batching, streaming tokens, per-token rate limits and quotas, response caching) and cost per request (**try first**, after a check of the building blocks) |
| C5 | **Design checkpoint** (60 min each) | Designs 11-15 on paper: a distributed key-value store, a job scheduler, a web crawler, proximity search (ride matching or nearby places), and an LLM assistant with retrieval, each compared with a real company's write-up |

</div>

</details>

**Resources**

- **Primary:** [System Design Primer](https://github.com/donnemartin/system-design-primer): free and comprehensive, with flashcards.
- [ByteByteGo](https://bytebytego.com/): Alex Xu's system design material, including the *System Design Interview* books.
- Revisit [Designing Data-Intensive Applications](https://dataintensive.net/) and [Fundamentals of Software Architecture](https://www.oreilly.com/library/view/fundamentals-of-software/9781098175504/) with design reviews in mind.

**On Synapse**

- [System Design from First Principles: the book's overview](/synapse/system-design-from-first-principles/index) (System Design)
- [The Delivery Framework](/synapse/system-design-from-first-principles/interview-playbook/delivery-framework) (System Design)
- [Design WhatsApp](/synapse/system-design-from-first-principles/case-studies/whatsapp) (System Design). Open it after your own attempt in Lesson 6
- [Design a News Feed](/synapse/system-design-from-first-principles/case-studies/news-feed) (System Design). Open it after your own attempt in Lesson 7

**Practice:** design 15 systems on paper, then compare your designs with how real companies describe theirs:

- a URL shortener, a rate limiter, notifications, payments, chat and a news feed
- ad-click aggregation, top-K trending, a metrics and logging pipeline, and typeahead
- a distributed key-value store, a job scheduler, a web crawler, proximity search, and an LLM assistant with retrieval

### U45 Cross-domain incident labs

★ Expert unit. You practice leading an incident, where the cause can hide in any layer from the network to the database.

<details>
<summary><strong>Lesson plan:</strong> 4 lessons and 2 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Managing incidents | Roles (incident commander, operations, communications), declaring an incident, mitigating first, a status cadence, handoffs; the SRE book's chapter on managing incidents |
| 2 | Postmortem culture | Blameless writing, building a timeline, root causes vs contributing factors, action items with owners, writing for executives with the conclusion first; the SRE book's postmortem chapter |
| 3 | Lab A: the p99 latency spike | Predict your score and check that you know the building blocks, then find a root cause that spans several layers by choosing one diagnostic at a time, down to a hotfix and a permanent fix (**try first**). **Bug hunt** |
| C1 | **Postmortem checkpoint** (60 min) | Lab A's blameless postmortem: timeline, root causes, hotfix and permanent fix |
| 4 | Lab B: distributed data corruption | Inspecting the system question by question, the 12-second partition's timeline traced to the double charges and the negative stock, then the code-level and architecture-level fixes (**try first**) |
| C2 | **Postmortem checkpoint** (60 min) | Lab B's blameless postmortem, then presented in 5 minutes as if to an engineering director |

</div>

</details>

**Resources**

- **Primary:** [Google SRE books](https://sre.google/books/): the chapters on incident response and postmortems.

**On Synapse**

- [Resilience & Incident Response](/synapse/system-design-from-first-principles/production-engineering/resilience-and-incidents) (System Design)

**Practice:** write a blameless postmortem for each lab, then present one in 5 minutes, as if to an engineering director.

### U46 Staff skills: writing, influence and multiplying others

You practice the work that isn't code: writing that drives decisions, leading without authority, and helping others grow. In this unit, you produce the work first. Then ask an experienced engineer to review it.

<details>
<summary><strong>Lesson plan:</strong> 8 lessons and 3 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | The Staff role | The four archetypes (tech lead, architect, solver, right hand), what changes from Senior, choosing work that matters, staying aligned with leadership |
| 2 | Design docs, RFCs and ADRs | Context, goals and non-goals, options, trade-offs and the decision; RFCs for cross-team changes; reviewing someone else's doc. **Bug hunt**: a design doc with hidden flaws |
| 3 | Writing for executives | The conclusion first, one-page briefs, the shape of a strategy document |
| C1 | **Writing checkpoint** (60 min) | One real design doc or ADR, then a critique from a Staff-level reviewer, then your revision |
| 4 | Influence without authority | Building consensus across teams, negotiating trade-offs, saying no well, disagreeing and committing |
| 5 | Multiplying others | Mentoring vs sponsorship, raising quality through standards and reviews, managing technical quality |
| 6 | Business and product sense | Your company's business model and metrics, what your systems cost, the case for technical debt and platform work in revenue, cost, risk or speed, technical debt as a portfolio, partnering with product managers, promotion packets and visible impact |
| C2 | **Influence checkpoint** (60 min) | Role-play a disagreement with a peer team's lead, then state your project's impact in business terms in three sentences (**prove it**) |
| 7 | Leading projects across teams | A directly responsible person for each decision, milestones and the critical path, estimates as ranges, a risk register, honest status updates (what changed, what's at risk, what you need), cutting scope without losing the goal, kickoffs, launch checklists and retrospectives |
| 8 | Interviewing and hiring | Structured interviews, rubrics written before the interview, signal vs noise, feedback a hiring committee can use, calibrating with other interviewers, avoiding bias |
| C3 | **Execution checkpoint** (60 min) | A one-page plan for a real or capstone cross-team migration (milestones, owners, risks and a first status update); then interview someone who plays a candidate on a design question (an AI can play the part), and write the feedback |

</div>

</details>

**Resources for technical writing**

- [Design Docs at Google (Malte Ubl)](https://www.industrialempathy.com/posts/design-docs-at-google/): the best short guide to the format.
- [Architectural Decision Records](https://adr.github.io/): templates and tooling.
- The guide on engineering strategy at [StaffEng](https://staffeng.com/), under Guides.

**Resources for influence**

- **Primary:** [Staff Engineer (Will Larson)](https://staffeng.com/book). Most of the book is free on [staffeng.com](https://staffeng.com/), including guides on working on what matters, staying aligned with authority, promotion packets and managing technical quality. The site also has interviews with Staff and Principal engineers from Stripe, Slack and Google.
- [The Staff Engineer's Path (Tanya Reilly, 2022)](https://www.oreilly.com/library/view/the-staff-engineers/9781098118723/): the best book on the day-to-day of the role. Its chapters on leading big projects also cover execution.

**Resources for execution and business sense**

- [Software Engineering at Google](https://abseil.io/resources/swe-book): free online; how a large engineering organization plans, reviews and ships.
- [An Elegant Puzzle (Will Larson)](https://lethain.com/elegant-puzzle/): planning, and hiring as a system.
- [The Software Architect Elevator (Gregor Hohpe)](https://architectelevator.com/book/): how architects connect the engine room to the executive floor.

[↑ Back to the path at a glance](#the-path-at-a-glance)

---

## Phase 4: Principal engineer (U47)

Principal engineers set technical direction for a whole organization or company, usually over several years. The work is mostly strategy and organizational design. Deep technical expertise is the foundation that earns you the right to do it.

The exact scope varies widely by company, so study what principals at your target company actually do.

### U47 Principal: technical strategy

You learn to write a strategy that is more than a list of goals, and to shape teams around the architecture you want. As in U46, you produce the work first and then ask for a review.

<details>
<summary><strong>Lesson plan:</strong> 5 lessons and 2 build checkpoints</summary>

<div>

| # | Lesson | What it covers |
| --- | --- | --- |
| 1 | Good strategy and bad strategy | Diagnosis, guiding policy and coherent actions; the hallmarks of bad strategy (fluff, goals posing as strategy). **Bug hunt**: a "strategy" that is really a list of goals |
| 2 | Multi-year technical bets | Roadmaps, build vs buy, platform bets, retiring legacy systems, reversible vs one-way decisions |
| 3 | Organizations and architecture | Conway's law, team types and interaction modes, cognitive load, shaping teams around the architecture you want |
| C1 | **Strategy checkpoint** (60 min) | The diagnosis and guiding policy for your area, critiqued by a reviewer who takes the role of engineering leadership |
| 4 | Systems thinking | Feedback loops, stocks and flows, delays, unintended consequences |
| 5 | Running the engineering organization | Team sizing, planning, migrations as organizational work, explaining technical risk and opportunity to executives, influencing hiring and org design, expertise recognized beyond your company (talks, open source, writing, standards) |
| C2 | **Strategy checkpoint** (60 min) | The full 2-3 year strategy (diagnosis, guiding policy, coherent actions): its single biggest bet, what would prove it wrong, and when you'd know (**prove it**) |

</div>

</details>

**Resources**

- **Primary:** [Good Strategy Bad Strategy (Richard Rumelt)](https://mitpressbookstore.mit.edu/book/9780307886231): the clearest framework for writing strategy that is not just a list of goals.
- [Team Topologies, 2nd edition (Skelton and Pais, 2025)](https://teamtopologies.com/book)
- [Thinking in Systems (Donella Meadows)](https://donellameadows.org/systems-thinking-book-sale/)
- [An Elegant Puzzle (Will Larson)](https://lethain.com/elegant-puzzle/): systems of engineering management, written by an engineering leader.
- [The Software Architect Elevator (Gregor Hohpe)](https://architectelevator.com/book/)
- Principal and Senior Staff interviews on [staffeng.com](https://staffeng.com/)

**Practice:** write a two-to-three-year technical strategy for your area and get engineering leadership to review it. Then track whether the bets pay off.

[↑ Back to the path at a glance](#the-path-at-a-glance)

---

## Quick reference and sources

**Core free resources**

- [Dev.java](https://dev.java/learn/): official Java tutorials from Oracle
- [Java Programming MOOC](https://java-programming.mooc.fi/): University of Helsinki, exercise-heavy; optional extra practice for Stages 1 and 2
- [Exercism Java track](https://exercism.org/tracks/java): free practice exercises with mentoring; optional extra practice, best kept for the end of the path
- [Spring Guides](https://spring.io/guides): short official tutorials for Spring Boot topics
- [roadmap.sh Java](https://roadmap.sh/java) and [Backend](https://roadmap.sh/backend) roadmaps: checklists to cross-check gaps
- [StaffEng](https://staffeng.com/): stories and guides from staff and principal engineers
- [How Should I Use AI as a College Student?](https://tobiasduerschmid.github.io/blog/how-should-i-use-ai-as-a-college-student/): evidence-based rules for learning with AI (see [Using AI while you learn](#using-ai-while-you-learn))

**Sources for the course mapping**

- [boot.dev backend path course list (official curriculum repo)](https://cdn.jsdelivr.net/gh/bootdotdev/curriculum@main/paths/backend.md)
- [boot.dev Back-end Developer Path](https://boot.dev/paths/backend)

### About the links

- **When checked:** a script opened every link on 28 Dec 2026. The links added on 30 Dec 2026 were opened that day.
- **Not confirmed that day:** the Kurose and Ross pages and the Hibernate guide did not respond. A few sites, such as O'Reilly and LeetCode, block scripts. Those links worked in an earlier check in November 2026, except a few added in December, so check them on first use.
- **Books:** book links go to the publisher's or author's page.

[↑ Back to the path at a glance](#the-path-at-a-glance)
