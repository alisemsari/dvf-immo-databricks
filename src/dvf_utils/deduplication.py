from pyspark.sql.window import Window
from pyspark.sql.functions import row_number, desc, col
def suprime_doublons(df):
        from pyspark.sql.window import Window
        from pyspark.sql.functions import row_number, desc,col

        w=(Window.partitionBy("id_mutation","id_parcelle",
                            "surface_reelle_bati",
                            "type_local").
                            orderBy(desc("ingestion_timestamp")))
        df=df.withColumn("rank",row_number().over(w)).filter(col("rank")==1).drop("rank")
        return df
# ============================================================
# 2. DEDOUBLONNAGE SUR UNE COLONNE
# ============================================================

def suprime_doublons_1_cle(df, colonne):

    w = (
        Window.partitionBy(colonne)
        .orderBy(desc("ingestion_timestamp"))
    )

    df = (
        df.withColumn("rank", row_number().over(w))
        .filter(col("rank") == 1)
        .drop("rank")
    )

    return df


# ============================================================
# 3. DEDOUBLONNAGE SUR DEUX COLONNES
# ============================================================

def suprime_doublons_2_cles(df, colonne1, colonne2):

    w = (
        Window.partitionBy(colonne1, colonne2)
        .orderBy(desc("ingestion_timestamp"))
    )

    df = (
        df.withColumn("rank", row_number().over(w))
        .filter(col("rank") == 1)
        .drop("rank")
    )

    return df