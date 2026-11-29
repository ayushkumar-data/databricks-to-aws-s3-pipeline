# databricks-to-aws-s3-pipeline
About the Project

I built this project to get hands-on experience with data engineering concepts and understand how data moves through different stages of a pipeline.

The project uses UPI transaction data and follows the Bronze, Silver, and Gold architecture in Databricks. I used PySpark for data processing, Delta tables to store the transformed data, and AWS S3 to store the final output.

I also configured a Databricks Workflow to execute all the notebooks sequentially, from raw data ingestion to the final S3 export.

Technologies Used

Databricks

Python / PySpark

Delta Lake

Databricks Workflows

AWS S3

Parquet

Project Workflow

1. Bronze Layer – Data Ingestion

Read the raw UPI transaction CSV file.

Renamed selected columns for consistency.

Added ingestion timestamp and source file information.

Stored the data as a Delta table.

2. Silver Layer – Data Cleaning

Handled null values and invalid records.

Trimmed unnecessary whitespace.

Checked duplicate transaction IDs and removed duplicates.

Stored valid and rejected records separately.

3. Gold Layer – Data Transformation

Created transaction date and transaction month columns.

Removed ingestion-related columns.

Stored the final transformed data as a Gold Delta table.

4. AWS S3 – Data Export

Connected Databricks to an AWS S3 bucket.

Read the Gold table from Databricks.

Exported the final dataset in Parquet format.

Verified the exported files in the S3 bucket.

Job Orchestration

Configured a Databricks Workflow to execute the notebooks in sequence:

Bronze → Silver → Gold → AWS S3 Export

This allows the complete pipeline to run through a single workflow instead of manually executing each notebook.

What I Learned

While working on this project, I got practical exposure to:

Building a multi-layer data pipeline.

Data cleaning and transformation using PySpark.

Working with Delta tables.

Creating and running Databricks Workflows.

Connecting Databricks with AWS S3.

Exporting data in Parquet format.

Future Improvements

Read the exported Parquet data back from S3 into Databricks.

Add more data quality checks.

Improve error handling and logging.

Explore additional AWS services.

This project is part of my ongoing learning journey in data engineering, with a focus on building practical skills in PySpark, Databricks, and cloud technologies.
