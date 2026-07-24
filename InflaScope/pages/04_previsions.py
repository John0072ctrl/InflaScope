import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import joblib
import numpy as np

st.set_page_config(page_title="Prévisions", page_icon="🔮", layout="wide")

st.markdown("##  Prévisions ML — Régression Linéaire")
st.divider()

# Charger les données et le modèle
df = pd.read_csv(r"C:\Users\DELL\OneDrive\Documents\Projet_fin_d_annee\InflaScope\donnees\dataset_final.csv")
modele = joblib.load(r"C:\Users\DELL\OneDrive\Documents\Projet_fin_d_annee\InflaScope\src\modele_inflation.pkl")

# Variables explicatives
X = df[["prix_petrole", "prix_ble", "fcfa_par_usd", "taux_interet", "masse_m2"]]
Y = df["inflation_pct"]

# Prédictions sur toutes les années
Y_pred = modele.predict(X)

# Graphique réel vs prédit
st.markdown("###  Réel vs Prédit (2000-2024)")
fig = go.Figure()
fig.add_trace(go.Scatter(x=df["annee"], y=df["inflation_pct"],
                         name="Réel", line=dict(color="#00ff88"),
                         marker=dict(size=8)))
fig.add_trace(go.Scatter(x=df["annee"], y=Y_pred,
                         name="Prédit", line=dict(color="#4488ff", dash="dash"),
                         marker=dict(size=8)))
fig.update_layout(
    plot_bgcolor="#0e1117", paper_bgcolor="#0e1117",
    font_color="white",
    xaxis_title="Année",
    yaxis_title="Inflation (%)"
)
st.plotly_chart(fig, use_container_width=True)

st.divider()

# Métriques du modèle
st.markdown("###  Performance du modèle")
col1, col2, col3 = st.columns(3)

from sklearn.metrics import mean_absolute_error, mean_squared_error
mae  = mean_absolute_error(Y, Y_pred)
rmse = np.sqrt(mean_squared_error(Y, Y_pred))
r2   = modele.score(X, Y)

with col1:
    st.metric("MAE", f"{mae:.2f}%", "Erreur moyenne")
with col2:
    st.metric("RMSE", f"{rmse:.2f}%", "Erreur quadratique")
with col3:
    st.metric("R²", f"{r2:.2f}", "Score du modèle")

st.divider()

# Simulation — prévision personnalisée
st.markdown("###  Simulateur de prévision")
st.markdown("Ajuste les variables pour simuler une prévision d'inflation :")

col1, col2, col3 = st.columns(3)
with col1:
    sim_petrole = st.slider("Prix pétrole ($/baril)", 20, 150, 80)
    sim_ble     = st.slider("Prix blé ($/tonne)", 100, 400, 200)
with col2:
    sim_change  = st.slider("FCFA/USD", 400, 800, 600)
    sim_taux    = st.slider("Taux BCEAO (%)", 1.0, 8.0, 3.5)
with col3:
    sim_m2      = st.slider("Masse M2 (% PIB)", 15.0, 60.0, 45.0)

# Prédiction avec les valeurs simulées
X_sim = pd.DataFrame([[sim_petrole, sim_ble, sim_change, sim_taux, sim_m2]],
                     columns=["prix_petrole", "prix_ble", "fcfa_par_usd", 
                              "taux_interet", "masse_m2"])
pred_sim = modele.predict(X_sim)[0]

# Afficher le résultat
if pred_sim < 3:
    st.success(f"### 🟢 Inflation prédite : {pred_sim:.2f}% — Situation normale")
elif pred_sim < 6:
    st.warning(f"### 🟠 Inflation prédite : {pred_sim:.2f}% — Surveillance renforcée")
else:
    st.error(f"### 🔴 Inflation prédite : {pred_sim:.2f}% — Action urgente requise")