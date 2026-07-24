import requests
import pandas as pd

# API FRED — prix ble
# Clé API gratuite FRED (publique pour usage éducatif)
url = "https://api.stlouisfed.org/fred/series/observations"
params = {
    "series_id": "PWHEAMTUSDM",
    "api_key": "d22d39394cc99378f79f46a944ace542",
    "file_type": "json",
    "frequency": "m",
    "observation_start": "2000-01-01",
    "observation_end": "2024-12-31"
}

print("Téléchargement prix ble(FRED)...")
response = requests.get(url, params=params)
response.raise_for_status()

data = response.json()
observations = data["observations"]

# Créer le dataframe
df = pd.DataFrame(observations)
df = df[["date", "value"]]
df.columns = ["date", "prix_ble"]
df["prix_ble"] = pd.to_numeric(df["prix_ble"], errors="coerce")
df = df.dropna()
df["annee"] = df["date"].str[:4].astype(int)

# Moyenne annuelle
ble_annuel = df.groupby("annee")["prix_ble"].mean().reset_index()
ble_annuel.columns = ["annee", "prix_ble"]

print(ble_annuel)

# Sauvegarder
ble_annuel.to_csv("InflaScope/donnees/prix_ble.csv", index=False)
print("Fichier sauvegardé : prix_ble.csv")