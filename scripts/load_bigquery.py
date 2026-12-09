import os
from google.cloud import bigquery

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "gcp-key.json"

PROJECT_ID = "ecommerce-elt-dw"
DATASET_ID = "raw"
DATA_DIR = "data"

TABLES = [
    "customers",
    "products",
    "orders",
    "order_items",
]

def load_csv_to_bigquery(client: bigquery.Client, table_name: str) -> None:
    table_id = f"{PROJECT_ID}.{DATASET_ID}.{table_name}"
    file_path = os.path.join(DATA_DIR, f"{table_name}.csv")

    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.CSV,
        skip_leading_rows=1,
        autodetect=True,
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,  # Overwrites table on each run
    )

    with open(file_path, "rb") as source_file:
        job = client.load_table_from_file(source_file, table_id, job_config=job_config)

    job.result()  # Wait for the job to complete
    table = client.get_table(table_id)
    print(f"Loaded {table.num_rows} rows into {table_id}")


if __name__ == "__main__":
    client = bigquery.Client(project=PROJECT_ID)
    for table in TABLES:
        load_csv_to_bigquery(client, table)
    print("All RAW tables loaded successfully!")