# Databricks notebook source
(spark.table("workspace.upi_project.gold_upi")
    .write.mode("overwrite")
    .parquet("s3://<your-bucket-name>/gold/upi/"))