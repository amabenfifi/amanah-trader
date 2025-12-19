import yfinance as yf
import pandas as pd
import numpy as np
import datetime

# --- FONCTIONS DE SIMULATION (Au cas où Yahoo bloque) ---
def generate_fake_data(ticker):
    print(f"⚠️ YAHOO BLOQUÉ : Génération de données de simulation pour {ticker}")
    return {
        "ticker": ticker,
        "price": 345.67,
        "sector": "Technologie (Mode Simulation)",
        "industry": "Auto-Constructeur",
        "market_cap": 800_000_000_000,
        "debt_ratio": 1.5,
        "cash_ratio": 12.0,
        "business_summary": f"Description simulée pour {ticker}. Connexion Yahoo difficile dans votre région. (MODE DÉMO)"
    }

def generate_fake_history():
    dates = pd.date_range(end=datetime.datetime.today(), periods=250)
    prices = 100 + np.cumsum(np.random.randn(250)) 
    df = pd.DataFrame(data={'Close': prices}, index=dates)
    return df

# --- FONCTIONS PRINCIPALES ---
def get_financial_data(ticker):
    print(f"📡 Tentative de connexion pour : {ticker}...")
    try:
        # VERSION SIMPLIFIÉE : On laisse yfinance gérer la connexion
        stock = yf.Ticker(ticker)
        
        # On essaie de forcer la récupération info
        info = stock.info 
        
        if not info or 'regularMarketPrice' not in info:
             # Si info vide, on tente fast_info (plus robuste)
             if hasattr(stock, 'fast_info') and stock.fast_info.last_price > 0:
                 return {
                    "ticker": ticker,
                    "price": stock.fast_info.last_price,
                    "sector": "Inconnu",
                    "industry": "Inconnu",
                    "market_cap": stock.fast_info.market_cap,
                    "debt_ratio": 0,
                    "cash_ratio": 0,
                    "business_summary": "Mode Fast Info"
                 }
             raise Exception("Données vides")
        
        return {
            "ticker": ticker,
            "price": info.get('currentPrice', 0),
            "sector": info.get('sector', 'Inconnu'),
            "industry": info.get('industry', 'Inconnu'),
            "market_cap": info.get('marketCap', 1),
            "debt_ratio": round((info.get('totalDebt', 0) / info.get('marketCap', 1)) * 100, 2),
            "cash_ratio": round((info.get('totalCash', 0) / info.get('marketCap', 1)) * 100, 2),
            "business_summary": info.get('longBusinessSummary', '')[:500]
        }

    except Exception as e:
        print(f"❌ ERREUR YAHOO ({e})... Activation du Mode Simulation.")
        return generate_fake_data(ticker)

def get_price_history(ticker):
    try:
        stock = yf.Ticker(ticker)
        history = stock.history(period="1y")
        if history.empty: return generate_fake_history()
        return history
    except Exception:
        return generate_fake_history()