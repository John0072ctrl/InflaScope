import pandas as pd

# On lit chaque fichier CSV — pd.read_csv lit un fichier et le transforme en tableau
inflation = pd.read_csv("InflaScope/donnees/inflation_senegal.csv")
ipc       = pd.read_csv("InflaScope/donnees/ipc_senegal_long.csv")
petrole   = pd.read_csv("InflaScope/donnees/prix_petrole.csv")
ble       = pd.read_csv("InflaScope/donnees/prix_ble.csv")
change    = pd.read_csv("InflaScope/donnees/taux_de_change.csv")
bceao     = pd.read_csv("InflaScope/donnees/taux_interet.csv")
m2        = pd.read_csv("InflaScope/donnees/masse_m2.csv")

# On fusionne tous les fichiers sur la colonne "annee"
# merge() colle deux tableaux ensemble sur une colonne commune
# how="inner" garde seulement les années présentes dans les deux tableaux
df = inflation.merge(ipc[["annee", "ipc"]], on="annee", how="left")
df = df.merge(petrole, on="annee", how="left")
df = df.merge(ble, on="annee", how="left")
df = df.merge(change[["annee", "fcfa_par_usd"]], on="annee", how="left")
df = df.merge(bceao, on="annee", how="left")
df = df.merge(m2[["annee", "masse_m2"]], on="annee", how="left")

# On renomme les colonnes pour que ce soit clair
df = df.rename(columns={
    "inflation": "inflation_pct",
    "prix_brent_moyen": "prix_petrole",
    "prix_ble_moyen": "prix_ble"
})

# On garde uniquement les colonnes utiles dans le bon ordre
df = df[["annee", "inflation_pct", "ipc", "prix_petrole", 
         "prix_ble", "fcfa_par_usd", "taux_interet", "masse_m2"]]

# On affiche le résultat
print(df.to_string())

# On sauvegarde
df.to_csv("InflaScope/donnees/dataset_final.csv", index=False)
print("\nFichier sauvegarde : dataset_final.csv")