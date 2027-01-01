"""Module to create a test DataFrame using PySpark."""

from pyspark.sql import DataFrame, SparkSession, types as T


def get_test_df(spark: SparkSession) -> DataFrame:
    "just a test dataframe"
    data: list[tuple[str, int]] = [
        ("Anton", 25),
        ("Bertha", 26),
        ("Caesar", 27),
    ]
    schema: T.StructType = T.StructType([T.StructField("name",T.StringType(),True),
                                        T.StructField("age",T.StringType(),True)
                                                      ])
    return spark.createDataFrame(data, schema=schema)