from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col
from pyspark.sql.types import StructType, StringType, IntegerType

# Inicializar Spark con el paquete de Kafka
spark = SparkSession.builder \
    .appName("StreamingViviendas") \
    .getOrCreate()

# 1. Definir el esquema de los datos que envía el productor
schema = StructType() \
    .add("Neighborhood", StringType()) \
    .add("SalePrice", IntegerType())

# 2. Leer de Kafka
raw_stream = spark.readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers", "localhost:9092") \
    .option("subscribe", "viviendas_topic") \
    .load()

# 3. Parsear el JSON
viviendas_df = raw_stream.selectExpr("CAST(value AS STRING)") \
    .select(from_json(col("value"), schema).alias("data")) \
    .select("data.*")

# 4. Procesamiento: Contar eventos por barrio
result = viviendas_df.groupBy("Neighborhood").count()

# 5. Salida a consola (para verificar que funciona)
query = result.writeStream \
    .outputMode("complete") \
    .format("console") \
    .start()

query.awaitTermination()