import google.generativeai as genai
import os
from dotenv import load_dotenv

# Charger la clé
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key)

print("🔍 Interrogation de Google pour lister VOS modèles disponibles...\n")

try:
    # On demande la liste officielle
    for m in genai.list_models():
        # On affiche seulement ceux qui servent à générer du texte
        if 'generateContent' in m.supported_generation_methods:
            print(f"✅ DISPONIBLE : {m.name}")
except Exception as e:
    print(f"❌ ERREUR : {e}")