## PGA Data Platform (Azure) — Personal Project

**API Data Source:** [`sportsdata.io`](https://discoverylab.sportsdata.io/developers/data-dictionary/golf)


### Overview
A Python-driven data platform on Azure for ingesting, transforming, and analyzing professional golf performance data.


### Key Features
- **Ingestion Pipeline:**
  - Built a Python-based pipeline to consume golf performance data from REST APIs.
  - Landed raw JSON payloads into **Azure Data Lake Storage Gen2** for durable, scalable storage.

- **Relational Data Model:**
  - Designed and implemented a **relational schema in Azure SQL Database**.
  - Optimized for analytics-ready querying of **players**, **tournaments**, and **results**.

- **Transform & Load:**
  - Developed automated **transform/load scripts using `pandas`**.
  - Normalized semi-structured API data into curated, query-friendly **SQL tables**.

- **Security & Documentation:**
  - Secured API keys and connection secrets with **Azure Key Vault**.
  - Documented architecture, setup, and usage in a public GitHub repository for easy onboarding and reproducibility.
 
## 🧩 Architecture Diagram

```mermaid
flowchart LR
    subgraph API["External Golf API"]
        A1[Players Endpoint]
        A2[Tournaments Endpoint]
        A3[Results Endpoint]
    end

    subgraph Ingestion["Ingestion Layer (Python)"]
        I1[ingest.py<br/>Fetch JSON<br/>Log metadata]
    end

    subgraph Raw["Raw Zone (ADLS Gen2)"]
        R1[raw/players/...]
        R2[raw/tournaments/...]
        R3[raw/results/...]
    end

    subgraph Curated["Curated Zone (ADLS Gen2)"]
        C1[curated/players.parquet]
        C2[curated/tournaments.parquet]
        C3[curated/results.parquet]
    end

    subgraph Transform["Transform & Load (Python + pandas)"]
        T1[transform_load.py<br/>Normalize JSON<br/>Upsert to SQL]
    end

    subgraph SQL["Serving Layer (Azure SQL Database)"]
        S1[(players)]
        S2[(tournaments)]
        S3[(results)]
    end


    API --> I1
    I1 --> R1
    I1 --> R2
    I1 --> R3

    R1 --> T1
    R2 --> T1
    R3 --> T1

    T1 --> C1
    T1 --> C2
    T1 --> C3

    T1 --> S1
    T1 --> S2
    T1 --> S3


