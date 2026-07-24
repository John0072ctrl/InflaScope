import requests
import pandas as pd
import zipfile
import io

url = "https://api.worldbank.org/v2/en/indicator/FP.CPI.TOTL?downloadformat=csv"
print("Telechargement des donnees")
response = requests.get(url)
print(response)
response.raise_for_status()

 

with zipfile.ZipFile(io.BytesIO(response.content)) as z:
    fichier_principal = [f for f in z.namelist() if f.startswith("API_")][0]
    with z.open(fichier_principal) as f:
        df = pd.read_csv(f, skiprows=4)
#
ipc_brut = df.to_csv("InflaScope/donnees/ipc_brut.csv", index=False)
#
        
senegal = df[df["Country Name"] == "Senegal"]  
colonnes = ["Country Name"] + [str(a) for a in range(2000, 2025)]
senegal = senegal[colonnes]
senegal.to_csv("InflaScope/donnees/ipc_senegal_large.csv", index=False)
   
senegal_long = senegal.melt(
    id_vars = "Country Name",
    var_name = "annee",
    value_name = "ipc"
)      

senegal_long.to_csv("InflaScope/donnees/ipc_senegal_long.csv", index=False)
senegal_long = senegal_long.rename(columns={"Country Name": "Pays"})
senegal_long.to_csv("InflaScope/donnees/ipc_senegal_long.csv", index=False)

#Nettoyage des donnees
senegal_long["annee"] = senegal_long["annee"].astype(int)

#Affichage de nos donnees
print(senegal_long.to_string())
