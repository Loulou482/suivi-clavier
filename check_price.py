import json
import re
import requests
from bs4 import BeautifulSoup

# --- CONFIGURATION ---
BUDGET_MAX = 85.00
NTFY_TOPIC = "alert-logitech-9482"  # Mets ici le nom exact de ton canal ntfy

PRODUITS = [
    {
        "nom": "Logitech MX Keys Mini (Noir)",
        "url": "https://www.coolblue.be/fr/produit/892131/logitech-mx-keys-mini-azerty-graphite.html"
    },
    {
        "nom": "Logitech MX Keys Mini (Rose)",
        "url": "https://www.coolblue.be/fr/produit/892133/logitech-mx-keys-mini-azerty-rose.html"
    }
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept-Language": "fr-BE,fr;q=0.9"
}

def envoyer_alerte(titre, message, url):
    requests.post(
        f"https://ntfy.sh/{NTFY_TOPIC}",
        data=message.encode("utf-8"),
        headers={
            "Title": titre.encode("utf-8"),
            "Click": url,
            "Tags": "keyboard,moneybag"
        }
    )

def extraire_prix(url):
    try:
        reponse = requests.get(url, headers=HEADERS, timeout=15)
        soup = BeautifulSoup(reponse.text, "html.parser")
        
        # Lecture des données structurées (JSON-LD) utilisées par Coolblue, Bol, etc.
        for script in soup.find_all("script", type="application/ld+json"):
            try:
                donnees = json.loads(script.string)
                if isinstance(donnees, list):
                    donnees = donnees[0]
                if "offers" in donnees:
                    offres = donnees["offers"]
                    if isinstance(offres, list):
                        offres = offres[0]
                    if "price" in offres:
                        return float(offres["price"])
            except Exception:
                continue
                
    except Exception as e:
        print(f"Erreur sur {url} : {e}")
    return None

if __name__ == "__main__":
    for produit in PRODUITS:
        prix = extraire_prix(produit["url"])
        print(f"{produit['nom']} : {prix} €")
        
        if prix is not None and prix <= BUDGET_MAX:
            envoyer_alerte(
                titre=f"Baisse de prix : {prix} € !",
                message=f"Le {produit['nom']} est passé à {prix} € (Budget max : {BUDGET_MAX} €).",
                url=produit["url"]
            )
