import requests
import pandas as pd

# API FRED — taux de change
# Clé API gratuite FRED (publique pour usage éducatif)
url = "https://api.stlouisfed.org/fred/series/observations"
params = {
    "series_id": "DEXUSEU",
    "api_key": "d22d39394cc99378f79f46a944ace542",
    "file_type": "json",
    "frequency": "m",
    "observation_start": "2000-01-01",
    "observation_end": "2024-12-31"
}

print("Téléchargement taux de change(FRED)...")
response = requests.get(url, params=params)
response.raise_for_status()

data = response.json()
observations = data["observations"]

# Créer le dataframe
df = pd.DataFrame(observations)
df = df[["date", "value"]]
df.columns = ["date", "taux_change"]
df["taux_change"] = pd.to_numeric(df["taux_change"], errors="coerce")
df = df.dropna()
df["annee"] = df["date"].str[:4].astype(int)

# Moyenne annuelle
taux_de_change_annuel = df.groupby("annee")["taux_change"].mean().reset_index()
taux_de_change_annuel.columns = ["annee", "taux_change"]

print(taux_de_change_annuel)

# Convertir EUR/USD en FCFA/USD
taux_de_change_annuel["fcfa_par_usd"] = 655.957 / taux_de_change_annuel["taux_change"]

# Supprimer la colonne EUR/USD (on n'en a plus besoin)
taux_change_moyen = taux_de_change_annuel[["annee", "fcfa_par_usd"]]

# Sauvegarder
taux_de_change_annuel.to_csv("InflaScope/donnees/taux_de_change.csv", index=False)
print("Fichier sauvegardé : taux_de_change.csv")