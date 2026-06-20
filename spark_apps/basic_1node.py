import time, psutil, logging
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, avg, count

logging.getLogger("py4j").setLevel(logging.ERROR)
logging.getLogger("pyspark").setLevel(logging.WARN)

start_time = time.time()
spark = SparkSession.builder \
    .appName("Basic_1Node") \
    .config("spark.hadoop.fs.defaultFS", "hdfs://localhost:9000") \
    .config("spark.sql.shuffle.partitions", "4") \
    .config("spark.default.parallelism", "2") \
    .getOrCreate()
spark.sparkContext.setLogLevel("WARN")
print("=== Базовое, 1 DataNode (parallelism=2) ===")

df = spark.read.option("header", True).csv("hdfs://localhost:9000/input/dataset_100k.csv")
df = df.withColumn("age", col("age").cast("int")) \
       .withColumn("gender", col("gender").cast("int")) \
       .withColumn("married", col("married").cast("int")) \
       .withColumn("num_of_kids", col("num_of_kids").cast("int"))
print("Данные загружены")

df_filtered = df.filter(col("age") > 30)
df_grouped = df_filtered.groupBy("city", "gender").agg(avg("age").alias("avg_age"), count("*").alias("count"))
df_result = df_grouped.orderBy("count", ascending=False)
df_result.write.mode("overwrite").csv("hdfs://localhost:9000/output/basic_1node")

process = psutil.Process()
memory_mb = process.memory_info().rss / (1024 * 1024)
end_time = time.time()
elapsed = end_time - start_time

print(f"Время: {elapsed:.2f} с, Память: {memory_mb:.2f} MB")
with open("/mnt/d/Laba_2/logs/exp1_1node_basic.log", "w") as f:
    f.write(f"elapsed_seconds={elapsed:.2f}\npeak_memory_mb={memory_mb:.2f}\n")
spark.stop()