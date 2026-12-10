# E-Commerce ELT Data Warehouse

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![dbt](https://img.shields.io/badge/dbt-Core-FF694B?logo=dbt&logoColor=white)](https://www.getdbt.com/)
[![BigQuery](https://img.shields.io/badge/Google%20BigQuery-4285F4?logo=googlebigquery&logoColor=white)](https://cloud.google.com/bigquery)
[![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?logo=github-actions&logoColor=white)](https://github.com/features/actions)
[![Looker Studio](https://img.shields.io/badge/Looker%20Studio-4285F4?logo=looker&logoColor=white)](https://lookerstudio.google.com/)

An end-to-end e-commerce ELT data platform built with **Google BigQuery, dbt, Python, Faker, GitHub Actions, and Looker Studio**.

The project generates realistic synthetic e-commerce data, loads it into BigQuery, transforms it into analytics-ready dimensional models, validates data quality with dbt tests, and presents business KPIs in a Looker Studio dashboard.

<p align="center">
  <img src="assets/dashboard.png" alt="E-Commerce KPI Dashboard" width="900">
</p>

---

## Table of Contents

- [Project Overview](#project-overview)
- [Architecture](#architecture)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Data Model](#data-model)
- [Dataset](#dataset)
- [Getting Started](#getting-started)
- [Running the Pipeline](#running-the-pipeline)
- [dbt Commands](#dbt-commands)
- [Data Quality](#data-quality)
- [CI/CD](#cicd)
- [Looker Studio](#looker-studio)
- [Configuration](#configuration)
- [Security](#security)
- [Troubleshooting](#troubleshooting)
- [Future Improvements](#future-improvements)
- [Author](#author)

---

## Project Overview

This project demonstrates a practical modern ELT workflow:

1. **Generate** synthetic e-commerce records with Python and Faker.
2. **Load** CSV files into BigQuery raw tables.
3. **Transform** raw data into cleaned staging views.
4. **Model** customer, product, and order facts into dbt marts.
5. **Test** primary keys, relationships, nullability, and accepted values.
6. **Automate** dbt execution and testing with GitHub Actions.
7. **Visualize** sales performance in Looker Studio.

The design separates ingestion, transformation, analytics modeling, and reporting so each layer can be developed, tested, and maintained independently.

---

## Architecture

```text
┌────────────────────────┐
│ Python + Faker         │
│ Synthetic data source  │
└────────────┬───────────┘
             │
             ▼
┌────────────────────────┐
│ CSV files in /data     │
└────────────┬───────────┘
             │
             ▼
┌────────────────────────┐
│ Google BigQuery        │
│ Dataset: ecommerce-elt-dw.raw
└────────────┬───────────┘
             │ dbt sources
             ▼
┌────────────────────────┐
│ dbt staging views      │
│ Dataset: staging       │
└────────────┬───────────┘
             │ dbt ref()
             ▼
┌────────────────────────┐
│ dbt analytics marts    │
│ Dataset: marts         │
└────────────┬───────────┘
             │
             ▼
┌────────────────────────┐
│ Looker Studio          │
│ Business dashboard     │
└────────────────────────┘
```

GitHub Actions runs the dbt build validation automatically for pushes and pull requests targeting `main`.

---

## Technology Stack

| Area | Technology | Responsibility |
|---|---|---|
| Cloud warehouse | Google BigQuery | Stores raw data and analytics models |
| Transformation | dbt Core | Builds staging and mart models |
| BigQuery adapter | dbt-bigquery | Connects dbt to Google BigQuery |
| Data generation | Python, Faker | Generates repeatable synthetic records |
| Data processing | Pandas | Creates and writes CSV datasets |
| Ingestion | google-cloud-bigquery | Loads CSV files into BigQuery |
| Automation | GitHub Actions | Runs dbt models and tests in CI |
| BI | Looker Studio | Presents dashboard visualizations |
| Authentication | Google Cloud service account | Authorizes BigQuery access |

---

## Project Structure

```text
ecommerce-elt-bigquery-dbt/
├── .github/
│   └── workflows/
│       └── dbt_ci.yml                 # dbt CI/CD workflow
├── assets/
│   └── dashboard.png                  # Looker Studio dashboard screenshot
├── data/
│   ├── customers.csv
│   ├── products.csv
│   ├── orders.csv
│   └── order_items.csv
├── dbt_project/
│   ├── macros/
│   │   └── generate_schema_name.sql
│   ├── models/
│   │   ├── staging/
│   │   │   ├── stg_customers.sql
│   │   │   ├── stg_products.sql
│   │   │   ├── stg_orders.sql
│   │   │   └── stg_order_items.sql
│   │   └── marts/
│   │       ├── dim_customers.sql
│   │       ├── dim_products.sql
│   │       ├── fct_orders.sql
│   │       └── schema.yml
│   ├── dbt_project.yml
│   ├── profiles.yml
│   └── models/sources.yml
├── scripts/
│   ├── generate_data.py               # Synthetic data generator
│   └── load_bigquery.py               # BigQuery CSV loader
├── .gitignore
├── requirements.txt
└── README.md
```

Generated CSV files, credentials, dbt logs, package directories, and dbt target artifacts are excluded from version control.

---

## Data Model

### Source and staging tables

| Model | Description |
|---|---|
| `raw.customers` | Customer source records |
| `raw.products` | Product source records |
| `raw.orders` | Order source records |
| `raw.order_items` | Order-line source records |
| `stg_customers` | Cast and normalized customer records |
| `stg_products` | Cast and normalized product records |
| `stg_orders` | Cast and normalized order records |
| `stg_order_items` | Item quantities, prices, and line totals |

### Analytics marts

| Model | Type | Description |
|---|---|---|
| `dim_customers` | Dimension | Customer attributes and aggregated order behavior |
| `dim_products` | Dimension | Product attributes and aggregated sales performance |
| `fct_orders` | Fact | Order-level totals and order status |

### Relationships

```text
dim_customers.customer_id ←── fct_orders.customer_id
dim_products.product_id   ←── stg_order_items.product_id
stg_orders.order_id       ←── stg_order_items.order_id
```

### Key metrics

- `total_orders`
- `lifetime_spend`
- `total_items`
- `total_amount`
- `total_units_sold`
- `total_revenue`

---

## Dataset

The deterministic data generator creates the following default volumes:

| Entity | Default rows |
|---|---:|
| Customers | 500 |
| Products | 50 |
| Orders | 2,000 |
| Order items | Approximately 5,000–8,000 |

The number of order items varies because each order contains a random number of products from one to four.

Faker and Python random seeds are fixed in `scripts/generate_data.py` to produce repeatable results.

### Customer fields

- `customer_id`
- `first_name`
- `last_name`
- `email`
- `country`
- `created_at`

### Product fields

- `product_id`
- `product_name`
- `category`
- `price`

### Order fields

- `order_id`
- `customer_id`
- `order_date`
- `status`

### Order item fields

- `order_item_id`
- `order_id`
- `product_id`
- `quantity`
- `unit_price`

The staging order-item model derives `line_total` as:

```sql
quantity * unit_price
```

---

## Getting Started

### Prerequisites

- Python 3.11 or newer
- Git
- Google Cloud project with BigQuery enabled
- BigQuery datasets: `raw`, `staging`, and `marts`
- Google Cloud service account with access to run jobs and manage tables
- A service account JSON key for local development

### 1. Clone the repository

```bash
git clone https://github.com/yassinchahbane/ecommerce-elt-bigquery-dbt.git
cd ecommerce-elt-bigquery-dbt
```

### 2. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

## Running the Pipeline

### 1. Configure Google Cloud

The repository currently uses:

```text
Project: ecommerce-elt-dw
Location: US
Raw dataset: raw
Staging schema: staging
Marts schema: marts
```

Update these values consistently in:

- `scripts/load_bigquery.py`
- `dbt_project/profiles.yml`
- `dbt_project/models/sources.yml`

Place the service account key in the repository root:

```text
gcp-key.json
```

The key is excluded by `.gitignore` and must never be committed.

### 2. Set authentication

Windows PowerShell:

```powershell
$env:GOOGLE_APPLICATION_CREDENTIALS="$PWD\gcp-key.json"
```

macOS/Linux:

```bash
export GOOGLE_APPLICATION_CREDENTIALS="$PWD/gcp-key.json"
```

### 3. Generate data

Run from the repository root:

```bash
python scripts/generate_data.py
```

This creates the four CSV files in `data/`.

### 4. Load raw tables

Update `PROJECT_ID` in `scripts/load_bigquery.py` if necessary, then run:

```bash
python scripts/load_bigquery.py
```

The loader replaces these BigQuery tables:

- `raw.customers`
- `raw.products`
- `raw.orders`
- `raw.order_items`

### 5. Run dbt

```bash
cd dbt_project
dbt run --profiles-dir .
dbt test --profiles-dir .
```

---

## dbt Commands

Run all models:

```bash
dbt run --profiles-dir .
```

Run staging models only:

```bash
dbt run --select staging --profiles-dir .
```

Run marts only:

```bash
dbt run --select marts --profiles-dir .
```

Run all data quality tests:

```bash
dbt test --profiles-dir .
```

Compile SQL:

```bash
dbt compile --profiles-dir .
```

Generate and serve dbt documentation:

```bash
dbt docs generate --profiles-dir .
dbt docs serve --profiles-dir .
```

Clean generated dbt artifacts:

```bash
dbt clean
```

---

## Data Quality

Data quality tests are defined in `dbt_project/models/marts/schema.yml`.

### `dim_customers`

- `customer_id` is unique.
- `customer_id` is not null.

### `dim_products`

- `product_id` is unique.
- `product_id` is not null.

### `fct_orders`

- `order_id` is unique.
- `order_id` is not null.
- `customer_id` is not null.
- `customer_id` references `dim_customers.customer_id`.
- `status` contains only:
  - `completed`
  - `cancelled`
  - `returned`

These tests catch duplicate keys, broken relationships, missing records, and invalid status values.

---

## CI/CD

The GitHub Actions workflow is located at:

```text
.github/workflows/dbt_ci.yml
```

It runs on every push or pull request targeting `main` and performs the following steps:

1. Checks out the repository.
2. Sets up Python 3.11.
3. Installs `requirements.txt`.
4. Creates a temporary credential file from `GCP_SA_KEY`.
5. Runs all dbt models.
6. Runs all dbt tests.

### Required GitHub secret

Create a repository secret named:

```text
GCP_SA_KEY
```

Add the complete JSON content of a Google Cloud service account key as the secret value.

Do not place the key directly in workflow YAML or commit it to source control.

---

## Looker Studio

The dashboard screenshot is available at:

```text
assets/dashboard.png
```

Looker Studio can connect directly to the BigQuery mart tables. The dashboard is designed around metrics such as:

- Total revenue
- Total orders
- Customer count
- Revenue by product category
- Revenue by customer
- Top-selling products
- Order status distribution
- Sales trends over time

---

## Configuration

### dbt profile

`dbt_project/profiles.yml` uses the `service-account` authentication method and the `prod` target.

```yaml
type: bigquery
method: service-account
project: ecommerce-elt-dw
dataset: staging
threads: 4
location: US
```

The keyfile is loaded from `GOOGLE_APPLICATION_CREDENTIALS`.

### Model materialization

`dbt_project/dbt_project.yml` configures:

| Model directory | Materialization | Schema |
|---|---|---|
| `models/staging` | View | `staging` |
| `models/marts` | Table | `marts` |

---

## Security

- Never commit `gcp-key.json`.
- Never commit generated CSV files.
- Never embed credentials in source code or workflow YAML.
- Grant the service account only the permissions required by this project.
- Store credentials with GitHub encrypted secrets.
- Rotate credentials immediately if a key is exposed.
- Prefer Workload Identity or Workload Identity Federation in production.

---

## Troubleshooting

### Authentication error

Verify the environment variable:

Windows PowerShell:

```powershell
echo $env:GOOGLE_APPLICATION_CREDENTIALS
```

macOS/Linux:

```bash
echo "$GOOGLE_APPLICATION_CREDENTIALS"
```

Confirm that the configured file exists and contains valid service account JSON.

### Dataset not found

Confirm that `raw`, `staging`, and `marts` exist in the configured BigQuery project.

### dbt cannot find the profile

Run dbt from `dbt_project` and pass the profile directory explicitly:

```bash
dbt run --profiles-dir .
```

### Permission denied

The service account may need permissions to:

- Run BigQuery jobs
- Read and write BigQuery data
- Create and update tables
- Access the configured datasets

### CSV loading failures

Check that:

- `data/*.csv` files exist.
- `scripts/generate_data.py` completed successfully.
- `PROJECT_ID` is correct.
- The service account can run jobs in the project.
- The raw dataset exists.

---

## Future Improvements

- Add incremental dbt models.
- Add dbt snapshots for slowly changing dimensions.
- Add a dedicated date dimension.
- Add customer and product segmentation.
- Add dbt source freshness checks.
- Add Python unit tests.
- Parameterize project and dataset names with environment variables.
- Add Terraform for BigQuery infrastructure.
- Replace static keys with Workload Identity Federation.
- Add orchestration with Airflow or Cloud Composer.
- Add data quality alerts and reporting.
- Add support for incremental and streaming ingestion.

---

## Author

**Yassin Chahbane**

GitHub: [@yassinchahbane](https://github.com/yassinchahbane)

Repository: [ecommerce-elt-bigquery-dbt](https://github.com/yassinchahbane/ecommerce-elt-bigquery-dbt)
