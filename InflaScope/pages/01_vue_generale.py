import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Vue Générale", page_icon="📊", layout="wide")

# Style
st.markdown("""
    <style>
        .metric-card {
            background-color: #1e2130;
            border: 1px solid #00ff88;
            border-radius: 8px;
            padding: 15px;
            text-align: center;
        }
    </style>
""", unsafe_allow_html=True)

# Titre
st.markdown("##  Vue Générale — Inflation au Sénégal")
st.divider()

# Charger les données
df = pd.read_csv(r"C:\Users\DELL\OneDrive\Documents\Projet_fin_d_annee\InflaScope\donnees\dataset_final.csv")

# KPI cards
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Inflation 2024", f"{df[df['annee']==2024]['inflation_pct'].values[0]:.1f}%", 
              delta=f"{df[df['annee']==2024]['inflation_pct'].values[0] - df[df['annee']==2023]['inflation_pct'].values[0]:.1f}%")

with col2:
    st.metric("Pic historique", f"{df['inflation_pct'].max():.1f}%", "2022")

with col3:
    st.metric("Inflation moyenne", f"{df['inflation_pct'].mean():.1f}%", "2000-2024")

with col4:
    st.metric("Années en crise", f"{len(df[df['inflation_pct'] > 6])}", "> 6%")

st.divider()

# Graphique principal
fig = px.line(df, x="annee", y="inflation_pct",
              title="Évolution de l'inflation au Sénégal (2000-2024)",
              labels={"annee": "Année", "inflation_pct": "Inflation (%)"},
              markers=True,
              color_discrete_sequence=["#00ff88"])

fig.add_hline(y=3, line_dash="dash", line_color="orange", annotation_text="Seuil alerte (3%)")
fig.add_hline(y=6, line_dash="dash", line_color="red", annotation_text="Seuil critique (6%)")
fig.update_layout(plot_bgcolor="#0e1117", paper_bgcolor="#0e1117",
                  font_color="white")

st.plotly_chart(fig, use_container_width=True)

st.divider()

# Tableau des données
st.markdown("### 📋 Données brutes")
st.dataframe(df, use_container_width=True)