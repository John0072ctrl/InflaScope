import streamlit as st
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="Alertes", page_icon="🚨", layout="wide")

st.markdown("##  Système d'Alerte Inflationniste")
st.divider()

# Charger les données
df = pd.read_csv(r"C:\Users\DELL\OneDrive\Documents\Projet_fin_d_annee\InflaScope\donnees\dataset_final.csv")

# Dernière année disponible
derniere_annee = df[df["annee"] == df["annee"].max()].iloc[0]
inflation_actuelle = derniere_annee["inflation_pct"]

# Fonction feu tricolore
def get_niveau(inflation):
    if inflation < 3:
        return "🟢 VERT", "Situation normale", "#00ff88"
    elif inflation < 6:
        return "🟠 ORANGE", "Surveillance renforcée", "#ffaa00"
    else:
        return "🔴 ROUGE", "Action urgente requise", "#ff4444"

niveau, message, couleur = get_niveau(inflation_actuelle)

# Affichage principal
st.markdown(f"""
    <div style='background-color:#1e2130; border: 2px solid {couleur};
                border-radius:10px; padding:20px; text-align:center;'>
        <h1 style='color:{couleur}'>{niveau}</h1>
        <h3 style='color:white'>Inflation {int(derniere_annee["annee"])} : 
            {inflation_actuelle:.1f}%</h3>
        <p style='color:{couleur}'>{message}</p>
    </div>
""", unsafe_allow_html=True)

st.divider()

# Tableau des seuils
st.markdown("###  Grille de niveaux d'alerte")
col1, col2, col3 = st.columns(3)

with col1:
    st.success("### 🟢 VERT\nInflation < 3%\n\nSituation normale\nAucune action requise")

with col2:
    st.warning("### 🟠 ORANGE\nInflation 3% – 6%\n\nSurveillance renforcée\nPréparer des mesures")

with col3:
    st.error("### 🔴 ROUGE\nInflation > 6%\n\nAction urgente\nIntervention immédiate")

st.divider()

# Historique des alertes
st.markdown("###  Historique des niveaux d'alerte (2000-2024)")

def get_couleur_annee(inflation):
    if inflation < 3:
        return "Vert"
    elif inflation < 6:
        return "Orange"
    else:
        return "Rouge"

df["niveau"] = df["inflation_pct"].apply(get_couleur_annee)

couleurs = {"Vert": "#00ff88", "Orange": "#ffaa00", "Rouge": "#ff4444"}
fig = go.Figure()

for niveau_val, couleur_val in couleurs.items():
    df_niveau = df[df["niveau"] == niveau_val]
    fig.add_trace(go.Bar(
        x=df_niveau["annee"],
        y=df_niveau["inflation_pct"],
        name=niveau_val,
        marker_color=couleur_val
    ))

fig.add_hline(y=3, line_dash="dash", line_color="orange")
fig.add_hline(y=6, line_dash="dash", line_color="red")
fig.update_layout(
    plot_bgcolor="#0e1117",
    paper_bgcolor="#0e1117",
    font_color="white",
    title="Inflation par année avec niveau d'alerte"
)
st.plotly_chart(fig, use_container_width=True)

# Suggestions d'action
st.divider()
st.markdown("###  Suggestions d'action selon le niveau")

st.markdown("""
| Niveau | Mesure recommandée |
|--------|-------------------|
| 🟢 Vert | Maintenir la politique monétaire actuelle |
| 🟠 Orange | Surveiller les prix des importations, préparer des subventions ciblées |
| 🔴 Rouge | Plafonner les prix, activer les réserves stratégiques, ajuster le taux BCEAO |
""")