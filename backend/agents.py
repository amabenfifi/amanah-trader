import os
import google.generativeai as genai
from dotenv import load_dotenv
import warnings

# 1. On cache les avertissements rouges inutiles
warnings.filterwarnings("ignore")

# 2. Chargement de la clé
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

# Configuration sécurisée
if not api_key:
    print("⚠️ Pas de clé API trouvée. Mode dégradé.")
else:
    genai.configure(api_key=api_key)
    # On utilise le modèle le plus stable
    model = genai.GenerativeModel('gemini-flash-latest')

def run_amanah_agent(ticker):
    """
    Fonction principale qui interroge l'IA.
    Elle est blindée contre les crashs (KeyError).
    """
    print(f"🤖 L'agent réfléchit sur : {ticker}...")

    # Le Prompt (La question qu'on pose à l'IA)
    prompt = f"""
    Tu es un expert en Finance Islamique. Analyse l'action {ticker}.
    
    1. L'activité est-elle Halal ? (Pas d'alcool, porc, jeux, banques, armement).
    2. Vérifie les ratios financiers (Dette < 33%, Cash < 33%).
    
    Donne un verdict clair : [HALAL], [HARAM] ou [DOUTEUX].
    Réponds en français, de manière concise.
    """

    try:
        # TENTATIVE DE CONNEXION À GOOGLE
        if not api_key:
            raise Exception("Clé API manquante")
            
        response = model.generate_content(prompt)
        
        # C'EST ICI QUE LA MAGIE OPÈRE
        # On renvoie le dictionnaire exact que le Frontend attend
        return {
            "analysis": response.text,  # <--- C'est la clé 'analysis' qui manquait !
            "data": {"status": "success"}
        }

    except Exception as e:
        # EN CAS D'ERREUR (Quota dépassé, Internet coupé, etc.)
        print(f"❌ ERREUR IA : {e}")
        
        # On renvoie une "Fausse" analyse pour ne pas faire planter l'app
        fallback_message = f"""
        ⚠️ **IA INDISPONIBLE (Mode Secours)**
        
        L'analyse automatique par Gemini n'a pas pu aboutir (Erreur de quota Google ou Connexion).
        
        **Analyse de secours pour {ticker} :**
        - Veuillez vérifier manuellement le secteur d'activité.
        - Regardez les chiffres financiers ci-dessus :
          * Si Dette > 33% : Risque Haram.
          * Si Cash > 33% : Risque Haram.
          
        *Réessayez dans 1 minute.*
        """
        
        return {
            "analysis": fallback_message, # <--- On renvoie quand même la clé 'analysis'
            "data": {"status": "error", "details": str(e)}
        }