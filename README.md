_**Databricks To AWS S3 Pipeline**_

About the Project

This is a hands-on data engineering project I built using UPI transaction data to understand how a data pipeline works, from raw data ingestion to cloud storage.

I followed the Bronze, Silver, and Gold architecture using Databricks and PySpark. I also configured a Databricks Workflow to execute all notebooks sequentially and export the final Gold dataset to an AWS S3 bucket in Parquet format.

**Technologies Used**

Databricks
Python
PySpark
Delta Lake
Databricks Workflows
AWS S3
Parquet

**Project Architecture**

Raw UPI Transaction Data (CSV)
              |
              v
       Bronze Layer
       (Data Ingestion)
              |
              v
       Silver Layer
    (Data Cleaning & Validation)
              |
              v
        Gold Layer
     (Data Transformation)
              |
              v
       AWS S3 Bucket
       (Parquet Files)

**Pipeline Workflow**

**1. Bronze Layer – Data Ingestion
**
Loaded raw UPI transaction data from a CSV file.
Renamed selected columns for consistency.
Added ingestion timestamp and source file information.
Stored the ingested data as a Delta table.

**2. Silver Layer – Data Cleaning**

Handled null and invalid records.
Trimmed unnecessary whitespace.
Checked duplicate transaction IDs and removed duplicates.
Stored valid and rejected records separately.

**3. Gold Layer – Data Transformation**

Created transaction date and transaction month columns.
Removed ingestion-related columns.
Stored the transformed data as a Gold Delta table.

**4. AWS S3 – Data Export**

Connected Databricks to an AWS S3 bucket.
Read the Gold table from Databricks.
Exported the final dataset in Parquet format.
Verified the exported files in the S3 bucket.

**Job Orchestration**

Configured a Databricks Workflow to execute all notebooks sequentially:

**Bronze → Silver → Gold → AWS S3 Export**

<img width="1666" height="825" alt="image" src="https://github.com/user-attachments/assets/0fd584af-9fb9-4663-befa-e3270585cd71" />


<img width="1158" height="737" alt="image" src="https://github.com/user-attachments/assets/7f3c4fea-2f86-4f70-958e-ceeb1c37a79b" />


**AWS Output:**

<img width="1880" height="503" alt="image" src="https://github.com/user-attachments/assets/c05a3d7e-3f6a-4fae-9fc9-3521d16e34ed" />


This allows the entire pipeline to run through a single workflow instead of manually executing each notebook.

**What I Learned**

Building a multi-layer data pipeline.
Data cleaning and transformation using PySpark.
Working with Delta tables.
Creating and running Databricks Workflows.
Connecting Databricks with AWS S3.
Exporting data in Parquet format.

**Future Improvements**

Read the exported Parquet data back into Databricks.
Add more data quality checks.
Improve error handling and logging.

This project is part of my ongoing learning journey in data engineering, with a focus on developing practical skills in PySpark, Databricks, and cloud technologies.
