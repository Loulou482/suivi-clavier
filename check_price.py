import os
import re
import requests
from bs4 import BeautifulSoup

# --- CONFIGURATION ---
BUDGET_MAX = 85.00  # Ton prix cible en euros
alert-logitech-9482 = "alerte-mx-mini-9482"  # Remplace par ton nom de canal ntfy

PRODUITS = [
    {
        "nom": "Logitech MX Keys Mini (Noir)",
        "url": "https://www.amazon.com.be/dp/B098JTC5BA"  # Mets l'URL exacte du modèle Noir
    },
    {
        "nom": "Logitech MX Keys Mini (Rose)",
        "url": "https://www.amazon.com.be/dp/B098JSK33V"  # Mets l'URL exacte du modèle Rose
    }
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "fr-FR,fr;q=0.9,en-US;q=0.8,en;q=0.7"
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
        
        # Sélecteurs courants pour le prix (ex: Amazon)
        prix_entier = soup.find("span", class_="a-price-whole")
        prix_fraction = soup.find("span", class_="a-price-fraction")
        
        if prix_entier and prix_fraction:
            entier = re.sub(r"[^\d]", "", prix_entier.text)
            fraction = re.sub(r"[^\d]", "", prix_fraction.text)
            return float(f"{entier}.{fraction}")
            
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
