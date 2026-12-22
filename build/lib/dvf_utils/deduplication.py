def suprime_doublons(df):
        from pyspark.sql.window import Window
        from pyspark.sql.functions import row_number, desc,col

        w=(Window.partitionBy("id_mutation","id_parcelle",
                            "surface_reelle_bati",
                            "type_local").
                            orderBy(desc("ingestion_timestamp")))
        df=df.withColumn("rank",row_number().over(w)).filter(col("rank")==1).drop("rank")
        return df