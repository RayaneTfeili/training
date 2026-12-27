# System Design

## Introduction

Today, we can ask AI to write code for us. However, system design cannot be completely delegated to AI: we need to understand the problem, choose an architecture, and evaluate the trade-offs.

This document aims to teach different system design methods and explain the components that commonly appear when designing a system.

## Chapter 1 — Every system is the same diagram

A system can be represented by three essential elements: a user, an application server that exposes the API, and a database. The server receives a request, communicates with the database when necessary, and sends a response back to the user.

```mermaid
flowchart LR
    User[User]
    API["App server<br/>The API"]
    Database[(Database)]

    User -->|request| API
    API -->|query| Database
    Database -->|result| API
    API -->|response| User
```

This simplified view provides a starting point for reasoning about a system. The following chapters will cover the responsibilities of each component and the associated architectural choices.

## Chapter 2 — Reliable, scalable, and maintainable

A good system has three major properties:

```mermaid
flowchart LR
    Reliable["Reliable<br/>Shield"]
    Scalable["Scalable<br/>10,000,000 users"]
    Maintainable["Maintainable<br/>Easy for a new engineer"]

    Reliable --- Scalable --- Maintainable
```

### Reliable

A reliable system continues to work correctly when failures occur.

- It remains available even if a server fails.
- It returns correct results after errors or partial failures.
- It uses backups, replicas, retries, and fault-tolerant components.

For example, if one application server stops, traffic can be redirected to another healthy server.

### Scalable

A scalable system can handle growth in traffic, users, data, or processing.

- **Vertical scaling:** add more resources to a single server.
- **Horizontal scaling:** add more servers.
- **Load balancing:** distribute requests across servers.
- **Caching:** serve frequently requested data faster.

For example, a system may grow from 10 users to 10,000,000 users and still respond within an acceptable time.

### Maintainable

A maintainable system is easy to operate, understand, modify, and extend.

- Code and documentation are clear.
- Components have focused responsibilities.
- Logs and monitoring make failures easier to diagnose.
- New engineers can contribute without needing to understand every detail at once.

Reliability, scalability, and maintainability are not isolated goals. They often require trade-offs. For example, adding replicas improves reliability and capacity, but increases operational and consistency complexity.

## Chapter 3 — Ship without breaking production

A safe deployment does not send an untested change directly to all users. It uses controlled environments and releases the change gradually.

### 1. Staging

Code is deployed first to a staging environment that resembles production.

```mermaid
flowchart LR
    Code[Code]
    Staging[Staging]
    Release[Production rollout]

    Code --> Staging
    Staging --> Release
```

The staging environment allows teams to test the application, infrastructure, configuration, and integrations before exposing the change to production traffic.

The deployment sequence can then be:

```mermaid
flowchart LR
    Code[Code]
    Staging[Staging]
    Five["5%"]
    Twenty["20%"]
    Fifty["50%"]
    Hundred["100%"]

    Code --> Staging
    Staging --> Five
    Five --> Twenty
    Twenty --> Fifty
    Fifty --> Hundred
```

### 2. Gradual rollouts

Instead of sending a change to every user at once, deploy it to a small percentage of users first.

- Start with 5% of users.
- Monitor errors, latency, and behavior.
- Expand to 20%, then 50%, and finally 100%.
- Stop or roll back the release if the metrics are not acceptable.

```mermaid
flowchart LR
    Code[Code]
    Staging[Staging]
    Five["5% of users"]
    Twenty["20% of users"]
    Fifty["50% of users"]
    Hundred["100% of users"]

    Code --> Staging
    Staging --> Five
    Five --> Twenty
    Twenty --> Fifty
    Fifty --> Hundred
```

This strategy limits the impact of a faulty release. A problem affects only a small group of users first, rather than the entire production system.

### 3. Fast rollbacks

A deployment must be reversible. If a new version causes errors or an operational incident, the system should return to the previous stable version quickly.

```mermaid
flowchart LR
    V1[Version 1]
    V2[Version 2 - Live]
    Rollback[Rollback]

    V1 --> V2
    V2 -->|problem detected| Rollback
    Rollback --> V1
```

Fast rollbacks reduce the duration of an outage and limit the number of affected users. Rollback procedures should be:

- Automated when possible.
- Tested before the deployment.
- Independent from the faulty application release.
- Fast enough to work under incident pressure.

A rollback should restore the previous application version and, when required, handle database and configuration compatibility.

### 4. Good monitoring

Monitoring provides the evidence needed to decide whether a deployment is healthy or should be rolled back.

```mermaid
flowchart LR
    Server1[Server 1]
    Server2[Server 2]
    Server3[Server 3]
    Logs[Logs]
    Metrics[Metrics and alerts]

    Server1 --> Logs
    Server2 --> Logs
    Server3 --> Logs
    Logs --> Metrics
```

Application servers should send logs and metrics to a centralized observability system. Useful signals include:

- Error rate.
- Request latency.
- CPU and memory usage.
- Throughput.
- Failed requests and retries.
- Business metrics affected by the release.

Alerts should notify the team when values exceed a defined threshold. Monitoring should compare the new version with the stable baseline so a regression is detected quickly.

Together, staging, gradual rollouts, fast rollbacks, and good monitoring form a safe deployment strategy. The goal is to detect problems early and minimize their impact on production.

## Chapter 4 — Scale out, not up

When a system reaches the limits of one machine, there are two ways to add capacity:

- **Scale up (vertical scaling):** give one machine more CPU, memory, or storage. This is straightforward, but a machine has a maximum size and can remain a single point of failure.
- **Scale out (horizontal scaling):** add more machines and distribute the work between them. This can increase capacity and resilience, but requires coordination between machines.

```mermaid
flowchart LR
    User[Users]
    User --> Server["One larger server<br/>Scale up"]

    MoreUsers[More users] --> LB[Load balancer]
    LB --> Server1[App server 1]
    LB --> Server2[App server 2]
    LB --> Server3[App server 3]
```

### Distribute application traffic

A load balancer sits in front of multiple application servers and routes each request to a healthy server. If one server fails, the load balancer can stop sending it traffic while the others continue serving requests.

```mermaid
flowchart LR
    Users[Users] --> LB[Load balancer]
    LB --> App1[App server 1]
    LB --> App2[App server 2]
    LB --> App3[App server 3]
```

Application servers should generally be stateless so that any healthy server can handle any request. Session state and shared data can be stored in a database or cache instead.

### Replicate for availability and read capacity

Replication keeps copies of data on more than one machine. A common database setup has a primary that handles writes and read replicas that serve read requests.

```mermaid
flowchart LR
    App[App server]
    Primary[(Primary<br/>writes)]
    Replica1[(Read replica)]
    Replica2[(Read replica)]

    App -->|writes| Primary
    App -->|reads| Replica1
    App -->|reads| Replica2
    Primary -. replication .-> Replica1
    Primary -. replication .-> Replica2
```

If a replica fails, other replicas can continue serving reads. If the primary fails, a replica may be promoted, depending on the database and failover setup. Replication improves availability and read throughput, but copies may lag behind the primary, so reads can briefly return stale data.

### Shard when one machine is no longer enough

Replication copies the same data; sharding splits a dataset into partitions and stores different partitions on different machines. For example, users A–M and N–Z could be stored on separate shards.

```mermaid
flowchart LR
    App[App servers]
    Router[Shard routing]
    Shard1[(Shard 1<br/>Users A-M)]
    Shard2[(Shard 2<br/>Users N-Z)]

    App --> Router
    Router --> Shard1
    Router --> Shard2
```

Sharding increases storage and write capacity beyond what one database machine can provide. The application or a routing layer must know which shard owns each record. Choosing a shard key is important: uneven keys can overload one shard, and changing the partition scheme later can be difficult. Shards can also have replicas for availability.

### Add caches and queues where they help

- **Cache:** store frequently accessed data in a fast layer such as Redis to reduce repeated work on application servers or databases. Cached data can become stale, so define how it is refreshed or invalidated.
- **Queue:** move slow or bursty work out of the request path. An application server can enqueue a job for background workers to process, allowing requests to return sooner and work to be retried.

These components add operational complexity. Introduce them to address a measured bottleneck or a clear reliability need, rather than adding them by default.

### A progressive system design interview approach

Start with the simplest architecture that meets the requirements, then evolve it as traffic and constraints grow:

1. **Level 1 — Basic application:** users send requests to an application server, which uses a database.
2. **Level 2 — More application capacity:** add a load balancer and multiple application servers.
3. **Level 3 — More data capacity and availability:** add database replicas; shard the data if one database can no longer handle the workload.
4. **Level 4 — Reduce pressure and handle background work:** add a cache and a queue where the workload justifies them.

At each step, explain the bottleneck being addressed, the benefits, and the trade-offs. Scaling out is not automatically better for every system: begin with a simple design, measure it, and add components when requirements demand them.

## Chapter 5 — SQL or NoSQL?

The choice between SQL and NoSQL depends on the shape of the data, how the application needs to access it, and the consistency guarantees it requires. Neither category is always faster or more scalable.

### SQL: relational data and joins

Relational databases such as PostgreSQL store data in tables with defined relationships. A user and their friendships can live in separate tables, linked by IDs. A join can combine them to answer a question such as "Who are Anna's friends?"

```mermaid
flowchart LR
    Users["Users table<br/>id, name"]
    Friends["Friends table<br/>user_id, friend_id"]
    Query["SQL JOIN"]
    Result["Anna's friends<br/>Sammy, Mia"]

    Users --> Query
    Friends --> Query
    Query --> Result
```

SQL is often a good fit when:

- Data has clear relationships and queries need joins.
- The application needs flexible queries across related tables.
- Transactions and constraints are important, such as for payments, orders, or ticket bookings.
- Correctness requires related changes to succeed or fail together.

Relational databases support schemas and constraints that help keep data valid. Many also support transactions with strong consistency guarantees.

### NoSQL: records shaped around access patterns

NoSQL is a broad category that includes document, key-value, wide-column, and graph databases. A document database such as MongoDB can store a profile as one self-contained document:

```json
{
  "name": "Anna",
  "city": "Paris",
  "work": "Acme"
}
```

Fetching Anna's profile can return the fields together in one read. Keeping data together can be convenient when the application usually reads or updates that whole record.

```mermaid
flowchart LR
    App[Application]
    Document[(Profile document<br/>name, city, work)]
    Profile[Anna's profile]

    App -->|get Anna| Document
    Document -->|one read| Profile
```

NoSQL databases can be a good fit when:

- The data is naturally self-contained or its shape changes frequently.
- The main queries are known in advance and can be served by the chosen data model.
- The system needs a particular distribution or throughput model offered by the database.

Some NoSQL models duplicate related data to avoid joins. This can make reads simpler, but updates and consistency across copies become the application's responsibility. NoSQL products differ significantly, so check the specific database's transaction, consistency, and query capabilities.

### A practical way to choose

```mermaid
flowchart TD
    Start[Understand the data and access patterns]
    Related{Many relationships<br/>or joins?}
    Exact{Need strong transactional<br/>correctness?}
    SelfContained{Mostly self-contained<br/>records?}
    SQL[Consider SQL]
    NoSQL[Consider a suitable NoSQL model]
    Evaluate[Compare specific databases<br/>against requirements]

    Start --> Related
    Related -->|yes| SQL
    Related -->|no| Exact
    Exact -->|yes| SQL
    Exact -->|no| SelfContained
    SelfContained -->|yes| NoSQL
    SelfContained -->|no or unsure| Evaluate
    SQL --> Evaluate
    NoSQL --> Evaluate
```

As a starting point, choose SQL when relationships, flexible queries, and transactional correctness are central. Consider NoSQL when the data and access patterns fit a particular NoSQL model. Then validate the choice against expected scale, operational needs, consistency requirements, and the team's experience.

The SQL-versus-NoSQL decision is not a rule that a system must use only one kind of database. Some systems use multiple data stores for different workloads, but each additional database brings operational and data consistency costs. Start with the simplest store that satisfies the requirements.

## Chapter 6 — Transactions: the ATM problem

Imagine an account has **$1,500**. An ATM tries to withdraw **$200** while, at nearly the same time, a phone app tries to withdraw **$1,500**. If both requests read the original balance before either updates it, each may decide there is enough money. Without safe coordination, the account could be overdrawn or one update could overwrite the other.

This is a **race condition**: the outcome depends on the timing and ordering of concurrent operations.

```mermaid
sequenceDiagram
    participant ATM
    participant DB as Account database
    participant Phone

    ATM->>DB: Read balance: $1,500
    Phone->>DB: Read balance: $1,500
    ATM->>DB: Withdraw $200
    Phone->>DB: Withdraw $1,500
    Note over ATM,Phone: Without concurrency control,<br/>both may act on the same stale balance
```

The application must treat checking the balance and changing it as one coordinated operation. Only one withdrawal should succeed in this example; the other must fail because the remaining balance is insufficient.

### ACID properties

Database transactions are commonly described by four properties:

- **Atomicity:** all changes in the transaction happen, or none do. A withdrawal must not debit the account without completing the corresponding operation.
- **Consistency:** each committed transaction preserves the database's rules, such as a balance not going below zero.
- **Isolation:** concurrent transactions do not produce an invalid result as if their operations were interleaved arbitrarily. The exact guarantee depends on the database and isolation level.
- **Durability:** once a transaction commits, its changes survive failures according to the database's durability guarantees.

### Make a withdrawal safe

A common approach is to perform the balance check and debit in one conditional database update inside a transaction:

```sql
BEGIN;

UPDATE accounts
SET balance = balance - 200
WHERE account_id = 123
  AND balance >= 200;
```

After the update, the application checks how many rows were affected. If exactly one row was updated, it commits; if zero rows were updated, it rolls back and rejects the withdrawal because the account does not exist or the balance is insufficient. The conditional update ensures the check and debit are evaluated together by the database. Use the database's documented transaction and isolation behavior, and handle errors rather than assuming every request succeeds.

```mermaid
flowchart TD
    Request[Withdrawal request]
    Transaction[Begin transaction]
    Check{Balance is sufficient?}
    Debit[Debit account]
    Commit[Commit]
    Reject[Reject and roll back]

    Request --> Transaction
    Transaction --> Check
    Check -->|yes| Debit
    Debit --> Commit
    Check -->|no| Reject
```

The same principle applies to ticket sales and inventory: reserve or decrement stock atomically so concurrent buyers cannot purchase the last item more than once. Tests should exercise simultaneous requests, not only sequential ones.

## Chapter 7 — Indexes: make reads fast

Finding a record in a large table without an index may require the database to scan many rows. An index is an additional data structure that helps the database find rows using selected columns, much like a book index points to the pages containing a topic.

For example, if the application often looks up users by email, add an index on the `email` column:

```sql
CREATE INDEX users_email_idx ON users (email);
```

```mermaid
flowchart LR
    Query[Find user by email]
    Index["Email index<br/>email → row location"]
    Table[(Users table)]
    Result[Matching user]

    Query --> Index
    Index --> Table
    Table --> Result
```

Without a suitable index, the database may need to check rows one by one. With an index, it can locate matching rows more directly. The exact performance depends on the table size, index type, query, and database query planner.

### The trade-off

Indexes improve some reads, but they are not free:

- They use additional storage.
- Inserts must add entries to relevant indexes.
- Updates to indexed columns and deletes must maintain the indexes.
- Too many indexes can increase write work and make database maintenance more expensive.

```mermaid
flowchart LR
    Index["Add an index"]
    Reads["+ Faster matching reads"]
    Writes["- More work on writes"]
    Storage["- More storage"]

    Index --> Reads
    Index --> Writes
    Index --> Storage
```

Create indexes to support real query patterns, such as frequent lookups, joins, or sorting. Avoid indexing every column by default. Check query plans and production metrics to confirm that an index helps; for example, PostgreSQL's `EXPLAIN` can show how a query is executed.

A unique index can also enforce a data rule, such as ensuring no two users share the same email:

```sql
CREATE UNIQUE INDEX users_email_unique_idx ON users (email);
```

Treat indexes as a balance: they can make important reads faster, while consuming storage and adding work to writes.

## Chapter 8 — LSM-trees vs. B-trees

Databases use different data structures to maintain indexes on disk. Two common designs are B-trees and log-structured merge-trees (LSM-trees). Both keep keys organized so the database can find data without scanning every row, but they handle writes differently.

### LSM-trees: batch writes and merge later

An LSM-tree first collects writes in an in-memory sorted structure called a **memtable**. The database also records writes in a write-ahead log (WAL) so it can recover them after a crash. When the memtable fills, it is written to disk as an immutable sorted file, commonly called an **SSTable**.

```mermaid
flowchart TD
    Writes[Writes]
    WAL[Write-ahead log]
    Memtable["Memtable<br/>sorted in memory"]
    SST1["SSTable 1<br/>on disk"]
    SST2["SSTable 2<br/>on disk"]
    Compaction[Compaction]
    Merged["Merged sorted files"]

    Writes --> WAL
    Writes --> Memtable
    Memtable -->|when full, flush| SST1
    Memtable -->|later flush| SST2
    SST1 --> Compaction
    SST2 --> Compaction
    Compaction --> Merged
```

Because writes can be buffered and written in larger sequential batches, LSM-trees are often a good fit for write-heavy workloads. As data accumulates in multiple files, a read may need to check the memtable and several SSTables. **Compaction** periodically merges files, removes obsolete versions, and helps control this read work.

### B-trees: keep data organized as a tree

A B-tree keeps keys sorted in pages arranged as a balanced tree. Each lookup follows the tree from its root toward the page containing the requested key. When a page fills, it can split and the tree is reorganized to remain balanced.

```mermaid
flowchart TD
    Root["Root page<br/>30 | 60"]
    Left["Leaf page<br/>keys below 30"]
    Middle["Leaf page<br/>keys 30-59"]
    Right["Leaf page<br/>keys 60 and above"]

    Root --> Left
    Root --> Middle
    Root --> Right
```

B-trees support efficient point lookups and ordered range scans. Inserts and updates modify tree pages, which may require extra page writes or splits. PostgreSQL uses B-tree as its default index type; SQLite also stores indexes using B-trees.

### Compare the trade-offs

| Structure | Typical strengths | Costs to consider |
| --- | --- | --- |
| **LSM-tree** | High write throughput; writes can be batched | Reads may check multiple files; compaction uses I/O and CPU |
| **B-tree** | Predictable lookups and efficient ordered range scans | Writes modify tree pages; page splits and random I/O can add work |

These are tendencies, not guarantees. Implementations use techniques such as caches, bloom filters, and buffering, and the actual results depend on the database, hardware, and workload.

### Choosing between them

- Consider an LSM-based database for workloads dominated by sustained writes, when its read and compaction behavior also meets the requirements.
- Consider a B-tree-based database for general-purpose relational workloads, point lookups, and ordered range queries.
- Benchmark representative reads, writes, and data sizes before choosing. Include compaction and background I/O in LSM tests, not just foreground write speed.

The right choice depends on the workload. A data structure that makes writes cheaper may add work to reads or background maintenance, and vice versa.

## Chapter 9 — The right database for the question

Choose a database based on the questions the system needs to answer. A specialized data model can make a common query efficient, but it does not replace understanding the workload and trade-offs.

### Text search: inverted indexes

For text search, an inverted index maps each word to the documents that contain it. Instead of opening every document to find the word "cat," the search system looks up "cat" and gets the matching document IDs.

```mermaid
flowchart LR
    Docs["Documents<br/>1: cat, sat<br/>2: dog, ran<br/>3: cat, hat<br/>4: my cat"]
    Index["Inverted index<br/>cat → 1, 3, 4<br/>dog → 2"]
    Search["Search for cat"]
    Results["Matching documents<br/>1, 3, 4"]

    Docs --> Index
    Search --> Index
    Index --> Results
```

Inverted indexes are used by search engines and full-text search systems. They can support efficient word and phrase queries, but the index must be updated as documents change and may require extra storage.

### Time-series data: measurements over time

Time-series databases are designed for timestamped measurements such as CPU usage, sensor readings, or vehicle telemetry. They commonly support queries over time ranges, aggregations, and downsampling. InfluxDB is one example.

```mermaid
flowchart LR
    CPU[CPU measurements]
    Sensors[Sensor readings]
    TSDB[(Time-series database)]
    Query["Query values over time"]
    Chart[Time-series chart]

    CPU --> TSDB
    Sensors --> TSDB
    TSDB --> Query
    Query --> Chart
```

The timestamps and common query patterns are central to the data model. Retention and downsampling policies can help manage large volumes of older measurements.

### Analytical queries: columnar databases

Columnar databases store values grouped by column rather than keeping each row's fields together. For an analytical query that calculates how many accounts have a balance over $500, the database can scan the balance column without reading unrelated columns such as name or city. ClickHouse is one example.

```mermaid
flowchart LR
    Name["Name column"]
    City["City column"]
    Balance["Balance column"]
    Query["Count balances over $500"]
    Result[Analytical result]

    Name -. not needed .-> Query
    City -. not needed .-> Query
    Balance --> Query
    Query --> Result
```

Columnar storage is often effective for aggregations over many rows and a subset of columns. It is generally less suited to workloads dominated by frequent updates to individual records.

### Match the store to the access pattern

| Main question or workload | Data structure to consider | Example |
| --- | --- | --- |
| "Which documents contain this word?" | Inverted index / search engine | Full-text search |
| "What was CPU usage over the last hour?" | Time-series database | InfluxDB |
| "How many balances are above a threshold?" | Columnar analytical database | ClickHouse |
| "What is this user's account balance?" | Relational or key-value database, depending on requirements | PostgreSQL or Redis |

These are starting points, not fixed rules. A system may keep its source-of-truth data in one database and build specialized indexes or analytical stores for other query patterns. Account for synchronization delay, consistency, and operational cost when using multiple stores.

## Chapter 10 — Choosing a data file format

A file format defines how data is represented and stored. Choose one based on how the data will be read, written, exchanged, and analyzed. Parquet, JSON, and XML serve different needs.

### Parquet: compact analytical data

Parquet is a **columnar** file format commonly used for analytics and large datasets. It groups data by column and supports compression. When a query needs only a few columns, an analytics engine can read those columns rather than loading every column in the dataset.

For example, to calculate average CPU usage, a query may read only the `timestamp` and `cpu_usage` columns from a Parquet file, skipping unrelated columns such as `host_name` or `region`. This can reduce disk I/O, especially when working with large files.

```text
Parquet file
├── timestamp column
├── cpu_usage column   <- read for this query
├── host_name column   <- skipped
└── region column      <- skipped
```

Parquet is a strong choice for data lakes, analytical pipelines, and batch processing. Compression effectiveness depends on the data and the codec selected; Parquet is not automatically the best format for small files or workloads that frequently update individual records.

### JSON: readable structured data

JSON represents data using objects, arrays, strings, numbers, booleans, and nulls:

```json
{
  "name": "Anna",
  "city": "Paris",
  "skills": ["Python", "SQL"]
}
```

JSON is easy for people to read and write, widely supported by programming languages and web APIs, and straightforward for AI tools to process as text. It is often used for API requests and responses, configuration, and exchanging records.

JSON is flexible and convenient, but it is a text format: large datasets can take more space and require parsing. It does not provide a built-in schema or validation rule by itself, though applications can define and enforce one.

### XML: explicit, tag-based structure

XML represents data with nested elements and attributes:

```xml
<person>
  <name>Anna</name>
  <city>Paris</city>
  <skills>
    <skill>Python</skill>
    <skill>SQL</skill>
  </skills>
</person>
```

The tags make the structure explicit. XML supports attributes, namespaces, and schema-based validation, which can be useful for document-oriented data and established enterprise integrations. It is generally more verbose than JSON, so it may be less convenient for compact web APIs.

### Quick comparison

| Format | Best suited for | Main trade-off |
| --- | --- | --- |
| **Parquet** | Compressed analytical datasets and reading selected columns | Not designed for convenient manual editing or frequent single-record updates |
| **JSON** | APIs, configuration, and readable structured data | Text can be verbose; schema rules must be defined separately |
| **XML** | Hierarchical documents and systems that require XML schemas or compatibility | More verbose and complex for common application data |

Use the format that matches the workload and ecosystem. A system may use JSON at an API boundary and store analytical history in Parquet; formats do not have to be an either-or choice.