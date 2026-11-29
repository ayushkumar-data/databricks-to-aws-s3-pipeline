# Databricks notebook source
from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("Spark DataFrame").getOrCreate()

# reading the raw file

bronze = spark.read.csv("dbfs:/Volumes/workspace/upi_project/raw_upi/upi.csv.csv",header=True, inferSchema=True)


# renaming the files by removing white space at the start/end & between

from pyspark.sql.functions import col,lit, current_timestamp
bronze = (bronze.withColumnRenamed("transaction id", "transaction_id").withColumnRenamed("transaction type","transaction_type").withColumnRenamed("amount (INR)","amount_INR"))



# tracking columns
bronze = (bronze.withColumn("ingestion_time", current_timestamp()).withColumn("source_file", lit("upi.csv")))



# finally saving the dataframe as a table

bronze.write.format("delta").mode("overwrite").saveAsTable("workspace.upi_project.bronze_upi")
# bronze.printSchema()
