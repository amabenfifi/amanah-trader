# ☪️ Amanah Trader AI

**Amanah Trader** is an AI-powered financial dashboard designed to help investors analyze stocks based on Islamic Finance principles (Sharia compliance). 

It combines real-time financial data with **Google's Gemini AI** to provide an instant "Halal" or "Haram" verdict, checking business activities and financial ratios (AAOIFI standards).

## 🚀 Features

* **🤖 AI Sharia Analyst:** Uses `Gemini 1.5 Flash` to analyze the company's business model for illicit activities (Alcohol, Gambling, Interest-based banking, etc.).
* **📊 Financial Screening:** Automatically calculates Debt/Market Cap and Cash/Market Cap ratios (Threshold: <33%).
* **📈 Interactive Charts:** Visualizes 1-year price history using **Plotly**.
* **🛡️ Robust Backend:** Includes a simulation mode to handle API connection failures gracefully.

## 🛠️ Tech Stack

* **Frontend:** Streamlit
* **AI Engine:** Google Generative AI (Gemini)
* **Data Source:** Yahoo Finance (`yfinance`)
* **Visualization:** Plotly
* **Backend:** Python

## 📦 Installation

1.  **Clone the repo:**
    ```bash
    git clone [https://github.com/votre-nom-utilisateur/amanah-trader.git](https://github.com/votre-nom-utilisateur/amanah-trader.git)
    cd amanah-trader
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Setup Environment:**
    Create a `.env` file in the root directory and add your Google API Key:
    ```
    GOOGLE_API_KEY=your_api_key_here
    ```

4.  **Run the App:**
    ```bash
    streamlit run frontend/app.py
    ```

## ⚠️ Disclaimer
This tool is for educational purposes only. Always consult with a qualified financial advisor or a Sharia scholar before making investment decisions.