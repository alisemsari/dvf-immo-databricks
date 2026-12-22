import pandas as pd


def charge_liste_nom_commune():
    url_nom_commune = "https://www.insee.fr/fr/statistiques/fichier/6051727/commune_2022.csv"

    df_ref = pd.read_csv(
        url_nom_commune,
        sep=",",
        encoding="utf-8-sig",
        dtype=str
    )

    liste_nom_commune = (
        df_ref[df_ref["TYPECOM"] == "COM"]["LIBELLE"]
        .dropna()
        .str.strip()
        .str.upper()
        .unique()
        .tolist()
    )

    return liste_nom_commune