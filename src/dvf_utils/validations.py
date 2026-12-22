from .cleaning import upper_trim_colonne
from .referentials import charge_liste_nom_commune
liste_nom_commune = charge_liste_nom_commune()
def valide_code_commune(column):
    return column.rlike(r"^(?:[0-9]{5}|2[AB][0-9]{3})$")


def valide_code_departement(column):
    return column.rlike(r"^(?:0[1-9]|1[0-9]|2[1-9]|[3-8][0-9]|9[0-5]|2[AB]|97[1-4]|976)$")


def valide_code_postal(column):
    return column.rlike(r"^(?:0[1-9][0-9]{3}|[1-8][0-9]{4}|9[0-7][0-9]{3})$")


def valide_coordonnees(latitude, longitude):
    return (
        latitude.cast("double").between(-21.4, 51.2)
        & longitude.cast("double").between(-63.2, 55.9)
    )


def valide_nom_commune(column):
    return upper_trim_colonne(column).isin(liste_nom_commune)


def valide_surface_bati(column):
    return column.between(9, 10000)


def valide_nombre_pieces(column):
    return column.between(1, 30)


def valide_surface_terrain(column):
    return column.between(20, 100000)


def valide_valeur_fonciere(column):
    return column.between(1000, 10000000)