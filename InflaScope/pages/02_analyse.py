import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from scipy import stats

st.set_page_config(page_title="Analyse", page_icon="🔍", layout="wide")

st.markdown("##  Analyse Détaillée")
st.divider()

# Charger les données
df = pd.read_csv(r"C:\Users\DELL\OneDrive\Documents\Projet_fin_d_annee\InflaScope\donnees\dataset_final.csv")

# Sidebar — filtres
st.sidebar.markdown("### Filtres")
annee_debut = st.sidebar.slider("Année début", 2000, 2024, 2000)
annee_fin   = st.sidebar.slider("Année fin",   2000, 2024, 2024)
df_filtre   = df[(df["annee"] >= annee_debut) & (df["annee"] <= annee_fin)]

# Graphique 1 — Inflation vs Pétrole
st.markdown("### Inflation vs Prix du pétrole")
fig1 = go.Figure()
fig1.add_trace(go.Scatter(x=df_filtre["annee"], y=df_filtre["inflation_pct"],
                          name="Inflation (%)", line=dict(color="#00ff88")))
fig1.add_trace(go.Scatter(x=df_filtre["annee"], y=df_filtre["prix_petrole"],
                          name="Prix pétrole ($)", yaxis="y2",
                          line=dict(color="#4488ff")))
fig1.update_layout(
    yaxis2=dict(overlaying="y", side="right"),
    plot_bgcolor="#0e1117", paper_bgcolor="#0e1117",
    font_color="white"
)
st.plotly_chart(fig1, use_container_width=True)

# Graphique 2 — Inflation vs Blé
st.markdown("### 🌾 Inflation vs Prix du blé")
fig2 = go.Figure()
fig2.add_trace(go.Scatter(x=df_filtre["annee"], y=df_filtre["inflation_pct"],
                          name="Inflation (%)", line=dict(color="#00ff88")))
fig2.add_trace(go.Scatter(x=df_filtre["annee"], y=df_filtre["prix_ble"],
                          name="Prix blé ($)", yaxis="y2",
                          line=dict(color="#ffaa00")))
fig2.update_layout(
    yaxis2=dict(overlaying="y", side="right"),
    plot_bgcolor="#0e1117", paper_bgcolor="#0e1117",
    font_color="white"
)
st.plotly_chart(fig2, use_container_width=True)

# Graphique 3 — Corrélations
st.markdown("###  Corrélations avec l'inflation")
correlations = df_filtre[["prix_petrole", "prix_ble", "fcfa_par_usd",
                           "taux_interet", "masse_m2"]].corrwith(df_filtre["inflation_pct"])
fig3 = px.bar(x=correlations.index, y=correlations.values,
              labels={"x": "Variable", "y": "Corrélation"},
              color=correlations.values,
              color_continuous_scale="RdYlGn")
fig3.update_layout(plot_bgcolor="#0e1117", paper_bgcolor="#0e1117",
                   font_color="white")
st.plotly_chart(fig3, use_container_width=True)

# Détection des pics
st.markdown("###  Années de crise détectées")
df_filtre = df_filtre.copy()
df_filtre["zscore"] = stats.zscore(df_filtre["inflation_pct"])
pics = df_filtre[df_filtre["zscore"].abs() > 1.5][["annee", "inflation_pct", "zscore"]]
pics.columns = ["Année", "Inflation (%)", "Z-score"]
st.dataframe(pics, use_container_width=True)