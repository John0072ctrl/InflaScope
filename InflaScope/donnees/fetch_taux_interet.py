import requests
import pandas as pd
import zipfile
import io

url = "https://api.worldbank.org/v2/en/indicator/FR.INR.RINR?downloadformat=csv"
print("Telechargement taux interet BCEAO")
response = requests.get(url)
response.raise_for_status()

with zipfile.ZipFile(io.BytesIO(response.content)) as z:
    fichier_principal = [f for f in z.namelist() if f.startswith("API_")][0]
    with z.open(fichier_principal) as f:
        df = pd.read_csv(f, skiprows=4)

senegal = df[df["Country Name"] == "Senegal"]
colonnes = ["Country Name"] + [str(a) for a in range(2000, 2025)]
senegal = senegal[colonnes]

senegal_long = senegal.melt(
    id_vars="Country Name",
    var_name="annee",
    value_name="taux_interet"
)

senegal_long = senegal_long.rename(columns={"Country Name": "Pays"})
senegal_long["annee"] = senegal_long["annee"].astype(int)
senegal_long = senegal_long.dropna()

print(senegal_long.to_string())
senegal_long.to_csv("InflaScope/donnees/taux_interet.csv", index=False)
print("Fichier sauvegarde : taux_interet.csv")