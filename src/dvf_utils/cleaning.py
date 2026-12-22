from pyspark.sql.functions import upper, lower, trim


def upper_trim_colonne(column):
    return upper(trim(column))


def lower_trim_colonne(column):
    return lower(trim(column))