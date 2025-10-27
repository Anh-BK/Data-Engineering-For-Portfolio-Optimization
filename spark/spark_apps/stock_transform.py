import os
import sys
import argparse

from pyspark.sql import SparkSession
from pyspark import SparkContext
from pyspark.sql.functions import explode, arrays_zip, from_unixtime, col
from pyspark.sql.types import DateType

 

def get_args_parser():
    parser = argparse.ArgumentParser('Stock transfom', add_help=False)

    parser.add_argument('--spark-master', type=str, default='local[*]')

    # aws connection
    parser.add_argument('--aws-access-key-id', type=str, default='')
    parser.add_argument('--aws-secret-access-key', type=str, default='')
    parser.add_argument('--endpoint', type=str, default='')
    parser.add_argument('--input-path', type=str, default='stockdata')
    parser.add_argument('--output-path', type=str, default='stockdata')

    return parser



def main(args): 
    spark = SparkSession.builder.appName("FormatStock") \
        .config("spark.hadoop.fs.s3a.endpoint", args.endpoint)  \
        .config("spark.hadoop.fs.s3a.access.key", args.aws_access_key_id) \
        .config("spark.hadoop.fs.s3a.secret.key", args.aws_secret_access_key) \
        .config("spark.hadoop.fs.s3a.impl", "org.apache.hadoop.fs.s3a.S3AFileSystem") \
        .config("spark.hadoop.fs.s3a.path.style.access", "true") \
        .config("spark.hadoop.fs.s3a.connection.ssl.enabled", "false") \
        .config("spark.driver.allowMultipleContexts", "true") \
        .getOrCreate()
    
    log4j = spark._jvm.org.apache.log4j
    logger = log4j.LogManager.getLogger(__name__)

    # Read a JSON file from an MinIO bucket using the access key, secret key, 
    # and endpoint configured above
    input_path = f"s3a://{args.input_path}/"
    logger.info(f"Input path: {input_path}")

    df = spark.read.option("header", "false") \
        .option("multiLine", "true") \
        .json(input_path)

    logger.info(f"schema: {df.printSchema()}")
    # Explode the necessary arrays
    df_exploded = df.select(
                        "timestamp",
                        col("fund_id"),
                        explode("indicators.adjclose.adjclose").alias("adjclose")
                    )

    df_zipped = df_exploded.select(
        arrays_zip("timestamp", "adjclose").alias("zipped"),
        "fund_id"
    )
    df_zipped = df_zipped \
                    .select("fund_id", explode("zipped").alias("col")) \
                    .select(
                        "fund_id",
                        col("col.timestamp").alias("timestamp"),
                        col("col.adjclose").alias("price")
                    )
    df_zipped = df_zipped.withColumn('date', from_unixtime('timestamp').cast(DateType()))

    # Store in Minio
    df_zipped.write \
        .mode("overwrite") \
        .option("header", "true") \
        .option("delimiter", ",") \
        .csv(f"s3a://{args.output_path}")

    spark.stop()
    print("Spark session stopped")
if __name__ == '__main__':

    parser = get_args_parser()
    args = parser.parse_args()

    main(args)