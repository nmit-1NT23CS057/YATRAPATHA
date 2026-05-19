
)

agg_df = df.groupBy("temple", "slot").agg(
    sum("people_count").alias("total_people")
)

agg_df.show()

# Save output
agg_df.toPandas().to_csv("output.csv", index=False)

print("✅ output.csv saved succ