# Databricks notebook source
from pyspark.sql.functions import col, to_date, date_format

gold = spark.table("workspace.upi_project.silver_upi")

gold_df = (gold
    .drop("ingestion_time", "source_file")
    .withColumn("transaction_date", to_date(col("timestamp")))
    .withColumn("transaction_month", date_format(col("timestamp"), "yyyy-MM")))



# just writing the dataframe to table

(gold_df.write.format("delta").mode("overwrite")
    .saveAsTable("workspace.upi_project.gold_upi"))

print(spark.table("workspace.upi_project.gold_upi").count())
