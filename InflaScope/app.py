import streamlit as st

# Configuration générale du site
st.set_page_config(
    page_title="InflaScope",
    page_icon="📈",
    layout="wide"
)

# Style CSS personnalisé — thème sombre type trading
st.markdown("""
    <style>
        .main { background-color: #0e1117; }
        h1 { color: #00ff88; font-family: monospace; }
        h2 { color: #ffffff; }
        p  { color: #cccccc; }
        .metric-card {
            background-color: #1e2130;
            border: 1px solid #00ff88;
            border-radius: 8px;
            padding: 15px;
            text-align: center;
        }
    </style>
""", unsafe_allow_html=True)

# Titre principal
st.markdown("#  InflaScope")
st.markdown("### Analyse et prévision de l'inflation au Sénégal")

st.divider()

# Description du projet
st.markdown("""
**InflaScope** est un outil d'aide à la décision publique qui analyse 
l'évolution de l'inflation au Sénégal de 2000 à 2024.

Il exploite des données macroéconomiques réelles pour :
- 🔍 **Détecter** les périodes de crise inflationniste
- 📊 **Analyser** les variables qui causent l'inflation
- 🚨 **Alerter** sur les catégories en zone critique
- 🔮 **Prédire** les tendances à court terme
""")

st.divider()

# Navigation
st.markdown("### 🗺️ Navigation")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.info("**📊 Vue générale**\nTableau de bord principal")

with col2:
    st.info("**🔍 Analyse**\nGraphiques détaillés")

with col3:
    st.warning("**🚨 Alertes**\nSystème feux tricolores")

with col4:
    st.success("**🔮 Prévisions**\nModèle ML")

st.divider()
st.caption("Données sources : World Bank, FRED — Projet L1 Big Data")