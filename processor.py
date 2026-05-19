from pyspark.sql import SparkSession
from pyspark.sql.functions import sum as spark_sum

# Create Spark session
spark = SparkSession.builder.appName("TempleAnalytics").getOrCreate()

# Load data
df = spark.read.csv(
    "ticket_data.csv",
    header=True,
    inferSchema=True
)

# Aggregate
agg_df = df.groupBy("temple", "slot").agg(
    spark_sum("people_count").alias("total_people")
)

# Show result
agg_df.show()

# Save output (safe for small data)
agg_df.toPandas().to_csv("output.csv", index=False)

print("✅ output.csv saved successfully")