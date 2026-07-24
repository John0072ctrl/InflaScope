import requests
import zipfile
import io
import pandas as pd

# URL officielle World Bank — inflation CPI annuel %
url = "https://api.worldbank.org/v2/en/indicator/FP.CPI.TOTL.ZG?downloadformat=csv"

print("Téléchargement des données World Bank...")
response = requests.get(url)
response.raise_for_status()

with zipfile.ZipFile(io.BytesIO(response.content)) as z:
    fichier_principal = [f for f in z.namelist() if f.startswith("API_")][0]
    with z.open(fichier_principal) as f:
        df = pd.read_csv(f, skiprows=4)

# On garde uniquement le Sénégal
senegal = df[df["Country Name"] == "Senegal"].copy()

# On garde les colonnes utiles : 2000 à 2024
colonnes = ["Country Name"] + [str(a) for a in range(2000, 2025)]
senegal = senegal[colonnes]

# On réorganise : une ligne par année (format long)
senegal_long = senegal.melt(
    id_vars="Country Name",
    var_name="annee",
    value_name="inflation"
)

# Nettoyage
senegal_long["annee"] = senegal_long["annee"].astype(int)
senegal_long = senegal_long.dropna(subset=["inflation"])
senegal_long = senegal_long.sort_values("annee").reset_index(drop=True)
senegal_long.columns = ["pays", "annee", "inflation"]

print("\nDonnées inflation Sénégal (2000-2024) :")
print(senegal_long.to_string())

# Sauvegarde
senegal_long.to_csv("InflaScope/donnees/inflation_senegal.csv", index=False)
print("\nFichier sauvegardé : InflaScope/donnees/inflation_senegal.csv")