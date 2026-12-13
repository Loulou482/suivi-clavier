import re
import requests
from playwright.sync_api import sync_playwright

# --- CONFIGURATION ---
BUDGET_MAX = 85.00
NTFY_TOPIC = "alert-logitech-9482"  # Mets ici le nom exact de ton canal ntfy

PRODUITS = [
    {
        "nom": "Logitech MX Keys Mini (Noir)",
        "url": "https://www.amazon.com.be/dp/B098JTC5BA"
    },
    {
        "nom": "Logitech MX Keys Mini (Rose)",
        "url": "https://www.amazon.com.be/dp/B098JSK33V"
    }
]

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

def extraire_prix(page, url):
    try:
        page.goto(url, wait_until="domcontentloaded", timeout=30000)
        page.wait_for_timeout(3000)  # Laisse la page charger le prix
        
        entier = page.locator("span.a-price-whole").first
        fraction = page.locator("span.a-price-fraction").first
        
        if entier.is_visible() and fraction.is_visible():
            e = re.sub(r"[^\d]", "", entier.inner_text())
            f = re.sub(r"[^\d]", "", fraction.inner_text())
            return float(f"{e}.{f}")
            
    except Exception as e:
        print(f"Erreur sur {url} : {e}")
    return None

if __name__ == "__main__":
    with sync_playwright() as p:
        navigateur = p.chromium.launch(headless=True)
        contexte = navigateur.new_context(
            user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
            locale="fr-BE"
        )
        page = contexte.new_page()
        
        for produit in PRODUITS:
            prix = extraire_prix(page, produit["url"])
            print(f"{produit['nom']} : {prix} €")
            
            if prix is not None and prix <= BUDGET_MAX:
                envoyer_alerte(
                    titre=f"Baisse de prix : {prix} € !",
                    message=f"Le {produit['nom']} est passé à {prix} € (Budget max : {BUDGET_MAX} €).",
                    url=produit["url"]
                )
        navigateur.close()
