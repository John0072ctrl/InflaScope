import requests
import pandas as pd

# API FRED — prix mensuel pétrole Brent ($/baril)
# Clé API gratuite FRED (publique pour usage éducatif)
url = "https://api.stlouisfed.org/fred/series/observations"
params = {
    "series_id": "DCOILBRENTEU",
    "api_key": "d22d39394cc99378f79f46a944ace542",
    "file_type": "json",
    "frequency": "m",
    "observation_start": "2000-01-01",
    "observation_end": "2024-12-31"
}

print("Téléchargement prix pétrole Brent (FRED)...")
response = requests.get(url, params=params)
response.raise_for_status()

data = response.json()
observations = data["observations"]

# Créer le dataframe
df = pd.DataFrame(observations)
df = df[["date", "value"]]
df.columns = ["date", "prix_brent"]
df["prix_brent"] = pd.to_numeric(df["prix_brent"], errors="coerce")
df = df.dropna()
df["annee"] = df["date"].str[:4].astype(int)

# Moyenne annuelle
petrole_annuel = df.groupby("annee")["prix_brent"].mean().reset_index()
petrole_annuel.columns = ["annee", "prix_brent_moyen"]

print(petrole_annuel)

# Sauvegarder
petrole_annuel.to_csv("InflaScope/donnees/prix_petrole.csv", index=False)
print("Fichier sauvegardé : prix_petrole.csv")