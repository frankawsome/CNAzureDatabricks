# Databricks notebook source
import time

# 无限循环
while True:
    print("This is a test message. Current timestamp:", time.strftime("%Y-%m-%d %H:%M:%S"))
    time.sleep(20)  # 每隔 20 秒执行一次


# COMMAND ----------

# Databricks notebook source
# MAGIC %md
# MAGIC ## Databricks Notebook 测试示例
# MAGIC 本示例展示了如何在 Databricks Notebook 中完成以下任务：
# MAGIC 1. 创建测试数据
# MAGIC 2. 使用 Spark DataFrame 进行简单的处理
# MAGIC 3. 数据可视化

# COMMAND ----------

# Step 1: 创建测试数据
from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, IntegerType, StringType

# 初始化 SparkSession（Databricks 中默认已初始化）
spark = SparkSession.builder.appName("DatabricksTest").getOrCreate()

# 定义数据
data = [
    (1, "Alice", 29),
    (2, "Bob", 35),
    (3, "Cathy", 28),
    (4, "David", 40),
    (5, "Eve", 30)
]

# 定义数据架构
schema = StructType([
    StructField("id", IntegerType(), True),
    StructField("name", StringType(), True),
    StructField("age", IntegerType(), True)
])

# 创建 DataFrame
df = spark.createDataFrame(data, schema)

# 显示数据
df.show()

# COMMAND ----------

# Step 2: 简单的数据处理
# 过滤年龄大于30的人员
filtered_df = df.filter(df.age > 30)
filtered_df.show()

# COMMAND ----------

# Step 3: 数据聚合
# 计算平均年龄
average_age = df.groupBy().avg("age").collect()[0][0]
print(f"平均年龄：{average_age}")

# COMMAND ----------

# Step 4: 数据可视化
# 将数据转换为 Pandas DataFrame
pandas_df = df.toPandas()

# 使用 Matplotlib 绘制柱状图
import matplotlib.pyplot as plt

plt.bar(pandas_df["name"], pandas_df["age"])
plt.xlabel("Name")
plt.ylabel("Age")
plt.title("Age of People")
plt.show()

# COMMAND ----------

# Step 5: 保存数据到文件（可选）
# 将 DataFrame 保存为 Parquet 文件
output_path = "/tmp/databricks_test_output.parquet"
df.write.mode("overwrite").parquet(output_path)
print(f"数据已保存到 {output_path}")
