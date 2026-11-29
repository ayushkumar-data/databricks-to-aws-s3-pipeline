# Databricks notebook source
from pyspark.sql.functions import col,trim,col
bronze = spark.table("workspace.upi_project.bronze_upi")    

# COMMAND ----------

silver = bronze
for c,t in silver.dtypes:
  if t == 'string':
      silver = silver.withColumn(c,trim(col(c)))
    

# COMMAND ----------

from pyspark.sql.functions import coalesce,lit
rules = (
    col("transaction_id").isNotNull() &
    col("timestamp").isNotNull() &
    col("amount_INR").isNotNull() &
    (col("amount_INR") > 0) &
    col("transaction_status").isNotNull() &
    col("fraud_flag").isin(0, 1)
)

flagged = silver.withColumn("is_valid", coalesce(rules, lit(False)))

good_df = flagged.filter(col("is_valid")).drop("is_valid")
rejected_df = flagged.filter(~col("is_valid")).drop("is_valid")

print("Good:", good_df.count(), "| Rejected:", rejected_df.count())

# COMMAND ----------

dups = (good_df.groupBy("transaction_id").count().filter(col("count") > 1))
print("Duplicate transaction ID's: ",dups.count())

silver = good_df.dropDuplicates(["transaction_id"])
print("After dedupe:", silver.count())

# COMMAND ----------

(silver.write.format("delta").mode("overwrite")
    .saveAsTable("workspace.upi_project.silver_upi"))

(rejected_df.write.format("delta").mode("overwrite")
    .saveAsTable("workspace.upi_project.rejected_upi"))

print(spark.table("workspace.upi_project.silver_upi").count())
print(spark.table("workspace.upi_project.rejected_upi").count())