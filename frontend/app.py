import streamlit as st
import sys
import os

# --- CORRECTION DU CHEMIN (Ajoutez ces 2 lignes) ---
# Cela permet à l'app de "voir" le dossier backend qui est juste au-dessus
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
# ---------------------------------------------------

import time
import plotly.graph_objects as go
from backend.finance_server import get_financial_data, get_price_history
from backend.agents import run_amanah_agent

# ... le reste du code ne change pas ...

# --- CONFIGURATION DE LA PAGE ---
st.set_page_config(
    page_title="Amanah AI Trader",
    page_icon="☪️",
    layout="centered"
)

# --- STYLE CSS (NOIR & OR) ---
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

try:
    local_css("frontend/style.css")
except:
    st.warning("⚠️ Fichier style.css non trouvé. Le design sera standard.")

# --- EN-TÊTE ---
st.markdown("<h1 style='text-align: center; color: #D4AF37;'>AMANAH TRADER AI</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: gray;'>L'Intelligence Artificielle au service de la Finance Islamique</p>", unsafe_allow_html=True)

# --- ZONE DE RECHERCHE ---
ticker = st.text_input("Entrez le symbole de l'action (ex: TSLA, AAPL, 2222.SR)", "TSLA")
analyze_btn = st.button("ANALYSER LA CONFORMITÉ")

# --- LOGIQUE D'APPLICATION ---
if analyze_btn:
    with st.spinner("🕵️‍♂️ L'Agent interroge les marchés et la Charia..."):
        
        # 1. Récupération des données financières
        financial_data = get_financial_data(ticker)
        
        if "error" in financial_data:
            st.error(f"Erreur : {financial_data['error']}")
        else:
            # --- AFFICHAGE DES MÉTRIQUES (3 Colonnes) ---
            col1, col2, col3 = st.columns(3)
            col1.metric("Prix", f"{financial_data['price']} $")
            col1.caption(f"Secteur : {financial_data['sector']}")
            
            col2.metric("Dette / Market Cap", f"{financial_data['debt_ratio']}%")
            col2.caption("Seuil Max: 33%")
            
            col3.metric("Cash / Market Cap", f"{financial_data['cash_ratio']}%")
            col3.caption("Seuil Max: 33%")

            # --- AFFICHAGE DU GRAPHIQUE (NOUVEAU !) ---
            st.markdown("---")
            st.subheader("📈 Évolution du Prix (1 an)")
            
            history = get_price_history(ticker)
            
            if history is not None:
                fig = go.Figure()
                
                # La courbe dorée
                fig.add_trace(go.Scatter(
                    x=history.index, 
                    y=history['Close'], 
                    mode='lines', 
                    name='Prix',
                    line=dict(color='#D4AF37', width=2)
                ))
                
                # Design épuré
                fig.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='white'),
                    height=350,
                    margin=dict(l=0, r=0, t=10, b=0),
                    xaxis=dict(showgrid=False),
                    yaxis=dict(showgrid=True, gridcolor='#333333')
                )
                st.plotly_chart(fig, use_container_width=True)

            # --- ANALYSE IA (GEMINI) ---
            st.markdown("---")
            st.subheader("🤖 Verdict de l'Agent Amanah")
            
            # Appel à l'IA
            result = run_amanah_agent(ticker)
            
            if "error" in result:
                st.error(result["error"])
            else:
                # Affichage du texte généré
                st.info(result['analysis'])
                
                # Affichage des métadonnées (optionnel, pour debug)
                #with st.expander("Voir les données brutes"):
                #    st.json(result['data'])