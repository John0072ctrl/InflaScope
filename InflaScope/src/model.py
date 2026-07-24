import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error
import joblib
import numpy as np

# 1. Charger les données
df = pd.read_csv(r"C:\Users\DELL\OneDrive\Documents\Projet_fin_d_annee\InflaScope\donnees\dataset_final.csv")

# 2. Définir X (variables explicatives) et Y (ce qu'on prédit)
X = df[["prix_petrole", "prix_ble", "fcfa_par_usd", "taux_interet", "masse_m2"]]
Y = df["inflation_pct"]

# 3. Diviser en train (2000-2019) et test (2020-2024)
# On filtre par année — pas de mélange aléatoire car c'est du temporel
X_train = X[df["annee"] <= 2019]
Y_train = Y[df["annee"] <= 2019]
X_test  = X[df["annee"] > 2019]
Y_test  = Y[df["annee"] > 2019]

print(f"Train : {len(X_train)} années | Test : {len(X_test)} années")

# 4. Créer et entraîner le modèle
modele = LinearRegression()
modele.fit(X_train, Y_train)

# 5. Faire des prédictions sur le test
Y_pred = modele.predict(X_test)

# 6. Évaluer le modèle
mae  = mean_absolute_error(Y_test, Y_pred)
rmse = np.sqrt(mean_squared_error(Y_test, Y_pred))

print(f"\nMAE  : {mae:.2f}%")
print(f"RMSE : {rmse:.2f}%")

# 7. Afficher réel vs prédit
print("\nAnnée | Réel  | Prédit")
for i, annee in enumerate(df[df["annee"] > 2019]["annee"].values):
    print(f"{annee}  | {Y_test.values[i]:.2f}% | {Y_pred[i]:.2f}%")

# 8. Sauvegarder le modèle
joblib.dump(modele, r"C:\Users\DELL\OneDrive\Documents\Projet_fin_d_annee\InflaScope\src\modele_inflation.pkl")
print("\nModèle sauvegardé : modele_inflation.pkl")