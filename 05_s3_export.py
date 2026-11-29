# pushing the cleaned and ready data to aws s3 bucket
(spark.table("workspace.upi_project.gold_upi")
    .write.mode("overwrite")
    .parquet("s3://<your-bucket-name>/gold/upi/"))
