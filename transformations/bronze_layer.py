import dlt
from pyspark.sql.functions import *

# =============================================
# 🥉 Bronze Layer: Raw JSON Ingestion with Autoloader
# =============================================
# These DLT tables use Spark Structured Streaming and Autoloader
# to ingest JSON files from specified cloud paths into Delta tables.
# Format: JSON (one record per line), location: /Volumes/tabular/...

@dlt.table(comment="Raw transaction data ingested from JSON")
def transactions_bronze_new():
    return (spark.readStream
            .format("cloudFiles")
            .option("cloudFiles.format", "json")
            .load('/Volumes/tabular/dataexpert/rohith_bronze_staging/transactions'))


@dlt.table(comment="Raw branch data ingested from JSON")
def branches_bronze_new():
    return (spark.readStream
            .format("cloudFiles")
            .option("cloudFiles.format", "json")
            .load("/Volumes/tabular/dataexpert/rohith_bronze_staging/branches/"))


@dlt.table(comment="Raw customer data ingested from JSON")
def customers_bronze_new():
    return (spark.readStream
            .format("cloudFiles")
            .option("cloudFiles.format", "json")
            .load("/Volumes/tabular/dataexpert/rohith_bronze_staging/customers/"))


@dlt.table(comment="Raw digital platform data ingested from JSON")
def digital_platforms_bronze_new():
    return (spark.readStream
            .format("cloudFiles")
            .option("cloudFiles.format", "json")
            .load("/Volumes/tabular/dataexpert/rohith_bronze_staging/digital_platforms/"))


@dlt.table(comment="Raw employee performance data ingested from JSON")
def employee_performance_bronze_new():
    return (spark.readStream
            .format("cloudFiles")
            .option("cloudFiles.format", "json")
            .load("/Volumes/tabular/dataexpert/rohith_bronze_staging/employee_performance/"))


@dlt.table(comment="Raw cost records ingested from JSON")
def costs_bronze_new():
    return (spark.readStream
            .format("cloudFiles")
            .option("cloudFiles.format", "json")
            .load("/Volumes/tabular/dataexpert/rohith_bronze_staging/costs/"))
