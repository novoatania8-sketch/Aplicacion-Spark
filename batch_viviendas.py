from pyspark.sql import SparkSession
from pyspark.sql.functions import col
import matplotlib.pyplot as plt

# Crear sesión Spark
spark = SparkSession.builder.appName("Batch Viviendas").getOrCreate()

# 1. Cargar datos
df = spark.read.csv("data/viviendas.csv", header=True, inferSchema=True)

print("=== DATOS INICIALES ===")
df.show(5)

# 2. Limpieza
df = df.dropna(subset=["SalePrice", "GrLivArea"])

# 3. Transformación
df = df.withColumn("Precio_m2", col("SalePrice") / col("GrLivArea"))

# 4. EDA
print("=== ESTADISTICAS ===")
df.describe().show()

print("=== PROMEDIO PRECIO POR BARRIO ===")
df.groupBy("Neighborhood").avg("SalePrice").show()

# 5. Visualización
pandas_df = df.toPandas()

pandas_df.groupby("Neighborhood")["SalePrice"].mean().sort_values().tail(10).plot(kind="barh")
plt.title("Top barrios por precio")
plt.show()

