import chromadb

# 1. Initialisation de la DB locale (volatile pour le test)
chroma_client = chromadb.Client()
collection = chroma_client.get_or_create_collection(name="halal_rules")

# 2. On injecte les règles AAOIFI au démarrage
def initialize_knowledge():
    rules = [
        "AAOIFI Règle 21 (Dette): La dette totale portant intérêt ne doit pas dépasser 33% de la capitalisation boursière (Market Cap).",
        "AAOIFI Règle 21 (Liquidités): Les liquidités (Cash) et placements à intérêt ne doivent pas dépasser 33% de la capitalisation boursière.",
        "AAOIFI Règle 21 (Secteurs): Il est interdit d'investir dans: Alcool, Porc, Armement, Tabac, Jeux d'argent, Cinéma pornographique, Banques conventionnelles (Riba).",
        "Purification: Si les revenus impurs (ex: intérêts bancaires minimes) sont inférieurs à 5%, l'investisseur doit purifier ses gains en donnant ce % en charité."
    ]
    ids = ["rule_debt", "rule_cash", "rule_sector", "rule_purification"]
    
    # On ajoute seulement si la collection est vide
    if collection.count() == 0:
        collection.add(documents=rules, ids=ids)

# 3. Fonction pour que l'Agent interroge la base (RAG)
def get_sharia_rules(query_text):
    results = collection.query(
        query_texts=[query_text],
        n_results=3
    )
    return results['documents'][0]

# On lance l'initialisation à l'import du fichier
initialize_knowledge()