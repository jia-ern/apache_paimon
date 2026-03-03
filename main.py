from pyspark.sql import SparkSession

def main():
    """Main function to demonstrate integration between Apache Paimon and Apache Iceberg."""
    print("Hello from apache-paimon!")

    # spark = SparkSession.builder \
    # .appName("Cross-Platform Demo") \
    # .config("spark.jars", "paimon-spark-3.4-1.3.0.jar, iceberg-spark-runtime-3.4_2.12-1.10.0.jar") \
    # .config("spark.sql.catalog.paimon_catalog", "org.apache.paimon.spark.SparkCatalog") \
    # .config("spark.sql.catalog.paimon_catalog.warehouse", "file:///<path-to>/warehouse/paimon") \
    # .config("spark.sql.catalog.iceberg_catalog", "org.apache.iceberg.spark.SparkCatalog") \
    # .config("spark.sql.catalog.iceberg_catalog.type", "hadoop") \
    # .config("spark.sql.catalog.iceberg_catalog.warehouse", f"file:///<path-to>/warehouse/iceberg") \
    # .config("spark.sql.catalog.iceberg_catalog.cache-enabled", "false") \
    # .config("spark.sql.extensions",
    #         "org.apache.paimon.spark.extensions.PaimonSparkSessionExtensions,org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions") \
    # .getOrCreate()

    spark = SparkSession.builder \
        .appName("Test Spark") \
        .getOrCreate()

    print("Spark session initialized successfully!")
    print("Spark version:", spark.version)


if __name__ == "__main__":
    main()
