# E-Commerce ELT Data Warehouse (GCP BigQuery + dbt + GitHub Actions)

An end-to-end ELT data warehouse built on **Google Cloud Platform (BigQuery Sandbox)** using **Python**, **Faker**, **dbt Core**, **GitHub Actions**, and **Looker Studio**.

## Architecture

```text
Python + Faker  ──▶  BigQuery (RAW)  ──▶  dbt Core (Staging & Marts)  ──▶  Looker Studio
                                                   │
                                            GitHub Actions (CI)
```

1. **Extract & Load**: Python (`Faker`, `pandas`, `google-cloud-bigquery`) generates realistic e-commerce datasets (`customers`, `products`, `orders`, `order_items`) and loads them into BigQuery `raw`.
2. **Transform & Test**: `dbt Core` (`dbt-bigquery`) transforms raw data into cleaned `staging` views and analytics-ready `marts` tables (`dim_customers`, `dim_products`, `fct_orders`), validated with `unique`, `not_null`, `relationships`, and `accepted_values` tests.
3. **CI/CD**: GitHub Actions automatically runs `dbt run` and `dbt test` on every push or pull request to `main`.
4. **BI & Reporting**: Looker Studio connects to the `marts` layer (with a Google Sheets export workaround for BigQuery Sandbox) to visualize key business KPIs.

---

## Tech Stack

- **Cloud & Storage**: Google Cloud Platform (BigQuery Sandbox)
- **Data Generation & Ingestion**: Python, Faker, Pandas
- **Transformation & Testing**: dbt Core, `dbt-bigquery`, SQL
- **CI/CD**: GitHub Actions
- **Visualization**: Looker Studio (Google Sheets workaround)

---

## Project Structure

```text
ecommerce-elt-bigquery-dbt/
├── assets/
│   └── dashboard.png          # Looker Studio dashboard screenshot
├── data/                      # Generated CSVs (gitignored)
├── dbt_project/
│   ├── models/
│   │   ├── staging/           # Cleaned views + sources.yml
│   │   └── marts/             # dim_customers, dim_products, fct_orders + schema.yml
│   ├── dbt_project.yml
│   └── profiles.yml
├── scripts/
│   ├── generate_data.py       # Faker dataset generator
│   └── load_bigquery.py       # BigQuery RAW loader
├── .github/workflows/
│   └── dbt_ci.yml             # Automated dbt run & test
└── requirements.txt
```

---

## How to Run Locally

1. **Clone & install dependencies**
   ```bash
   git clone https://github.com/<your-username>/ecommerce-elt-bigquery-dbt.git
   cd ecommerce-elt-bigquery-dbt
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

2. **Generate & load RAW data**
   - Place your GCP Service Account JSON key at `gcp-key.json` (gitignored).
   - Update `PROJECT_ID` in `scripts/load_bigquery.py`, `dbt_project/models/staging/sources.yml`, and `dbt_project/profiles.yml`.
   ```bash
   python scripts/generate_data.py
   python scripts/load_bigquery.py
   ```

3. **Run dbt models & tests**
   ```bash
   cd dbt_project
   dbt run --profiles-dir .
   dbt test --profiles-dir .
   ```

---

## KPI Dashboard (Looker Studio)

![Looker Studio KPI Dashboard](assets/dashboard.png)