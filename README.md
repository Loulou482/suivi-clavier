# ⌨️ Suivi Prix Clavier — Logitech MX Keys Mini

Robot automatisé en **Python** permettant de surveiller l'évolution des prix du clavier **Logitech MX Keys Mini** (versions Noir Graphite et Rose) sur Coolblue.be, avec envoi d'alertes push instantanées sur iPhone.

---

## 🎯 Objectif du projet

Éviter de vérifier manuellement les pages produits plusieurs fois par jour en déléguant la surveillance à un script exécuté automatiquement dans le cloud. Dès que le tarif de l'un des modèles passe sous un seuil prédéfini (**60,00 €**), une notification contenant le prix et le lien direct vers l'offre est envoyée sur mobile.

---

## 🏗️ Architecture & Fonctionnement

Le système repose sur trois briques légères, gratuites et 100 % autonomes :

1. **Extraction des données (`check_price.py`)**
   - Le script interroge les pages produits via `requests` et analyse le code HTML avec `BeautifulSoup4`.
   - Il extrait le tarif exact à partir des balises de données structurées **JSON-LD** (`application/ld+json`), garantissant une lecture fiable sans dépendre de la mise en page visuelle.
2. **Automatisation Cloud (`.github/workflows/surveillance.yml`)**
   - Un workflow **GitHub Actions** exécute le script toutes les 5 heures grâce à une tâche planifiée (`cron: '0 */5 * * *'`), ainsi qu'à la demande via `workflow_dispatch`.
3. **Alertes Push iOS (`ntfy.sh`)**
   - Si le prix détecté est inférieur ou égal à `BUDGET_MAX`, une requête HTTP `POST` est envoyée vers un canal privé **ntfy**, déclenchant une notification push immédiate sur iPhone.

---

## 🛠️ Stack technique

- **Langage :** Python 3.11
- **Bibliothèques :** `requests`, `beautifulsoup4`, `json`, `os`
- **CI/CD & Hébergement :** GitHub Actions (runner `ubuntu-latest`)
- **Notifications :** API REST [ntfy.sh](https://ntfy.sh) (application iOS)

---

## 📂 Structure du dépôt Configuration & Sécurité 

```text
suivi-clavier/
├── .github/
│   └── workflows/
│       └── surveillance.yml   # Planification automatique toutes les 5 heures
├── check_price.py             # Script de récupération des prix et d'envoi d'alertes
└── README.md                  # Documentation du projet

⚙️ Configuration & Sécurité
1. Seuil de prix et variable d'environnement
Les paramètres principaux se gèrent en tête du fichier check_price.py :

BUDGET_MAX = 60.00                    # Seuil de déclenchement de l'alerte (en euros)
NTFY_TOPIC = os.environ["NTFY_TOPIC"] # Lecture sécurisée du nom du canal ntfy

2. Protection des informations sensibles (GitHub Secrets)
Afin de ne pas exposer le nom du canal privé ntfy en clair dans un dépôt public :
Dans Settings > Secrets and variables > Actions, cliquer sur New repository secret, nommer la clé NTFY_TOPIC, coller le nom du canal privé, puis valider avec Add secret.
Le workflow .github/workflows/surveillance.yml injecte ce secret uniquement au moment de l'exécution (et GitHub le masque automatiquement dans les journaux) :

- name: Lancer le script
        env:
          NTFY_TOPIC: ${{ secrets.NTFY_TOPIC }}
        run: python check_price.py

3. Fréquence d'exécution
Pour modifier l'intervalle de vérification, ajuster l'expression cron dans .github/workflows/surveillance.yml :

on:
  schedule:
    - cron: '0 */5 * * *'  # Exécution toutes les 5 heures

📝 Retour d'expérience (Notes de conception)
Gestion des protections anti-bot : Une première version ciblant Amazon avec requests puis un navigateur headless (Playwright) s'est heurtée au filtrage des adresses IP cloud. Le basculement vers Coolblue.be et l'exploitation des données structurées JSON-LD a permis de réduire le temps d'exécution à ~7 secondes tout en éliminant les faux positifs.
Sécurité sur dépôt public : L'ajout de la clé privée via Add secret et sa lecture par os.environ évite d'exposer des identifiants en dur dans le code source.
