# ⌨️ Suivi Prix Clavier — Logitech MX Keys Mini

Robot automatisé en **Python** permettant de surveiller l'évolution des prix du clavier **Logitech MX Keys Mini** (versions Noir Graphite et Rose) sur Coolblue.be, avec envoi d'alertes push instantanées sur iPhone.

---

## 🎯 Objectif du projet

Éviter de vérifier manuellement les pages produits plusieurs fois par jour en déléguant la surveillance à un script exécuté automatiquement dans le cloud. Dès que le tarif de l'un des modèles passe sous un seuil prédéfini (**60,00 €**), une notification contenant le prix et le lien direct vers l'offre est envoyée sur mobile.

---

## 🏗️ Architecture & Fonctionnement

Le système repose sur trois briques légères, gratuites et 100 % autonomes :

1. **Extraction des données (`check_price.py`)**
   * Le script interroge les pages produits via `requests` et analyse le code HTML avec `BeautifulSoup4`.
   * Il extrait le tarif exact à partir des balises de données structurées **JSON-LD** (`application/ld+json`), garantissant une lecture fiable sans dépendre de la mise en page visuelle.
2. **Automatisation Cloud (`.github/workflows/surveillance.yml`)**
   * Un workflow **GitHub Actions** exécute le script toutes les 5 heures grâce à une tâche planifiée (`cron: '0 */5 * * *'`), ainsi qu'à la demande via `workflow_dispatch`.
3. **Alertes Push iOS (`ntfy.sh`)**
   * Si le prix détecté est inférieur ou égal à `BUDGET_MAX`, une requête HTTP `POST` est envoyée vers un canal privé **ntfy**, déclenchant une notification push immédiate sur iPhone.

---

## 🛠️ Stack technique

* **Langage :** Python 3.11
* **Bibliothèques :** `requests`, `beautifulsoup4`, `json`
* **CI/CD & Hébergement :** GitHub Actions (runner `ubuntu-latest`)
* **Notifications :** API REST [ntfy.sh](https://ntfy.sh) (application iOS)

---

## 📂 Structure du dépôt

```text
suivi-clavier/
├── .github/
│   └── workflows/
│       └── surveillance.yml   # Planification automatique toutes les 5 heures
├── check_price.py             # Script de récupération des prix et d'envoi d'alertes
└── README.md                  # Documentation du projet

⚙️ Configuration
Les paramètres principaux se modifient directement en tête du fichier check_price.py :

BUDGET_MAX = 60.00                  # Seuil de déclenchement de l'alerte (en euros)
NTFY_TOPIC = "votre-canal-prive"    # Nom du topic configuré dans l'application ntfy

Pour modifier la fréquence d'exécution, ajuster l'expression cron dans .github/workflows/surveillance.yml :
on:
  schedule:
    - cron: '0 */5 * * *'  # Exécution toutes les 5 heures

Retour d'expérience (Notes de conception)

Gestion des protections anti-bot : Une première version ciblant Amazon avec requests puis un navigateur headless (Playwright) s'est heurtée au filtrage des adresses IP cloud. Le basculement vers Coolblue.be et l'exploitation des données structurées JSON-LD a permis de réduire le temps d'exécution à ~7 secondes tout en éliminant les faux positifs.


Voici un fichier **`README.md`** complet, clair et professionnel que tu peux ajouter directement à la racine de ton dépôt GitHub (`suivi-clavier`).

Pour l'ajouter : sur la page principale de ton dépôt, clique sur le bouton vert **Add a README** (en bas de la liste des fichiers), colle le texte ci-dessous, puis clique sur **Commit changes...**.

```markdown
# ⌨️ Suivi Prix Clavier — Logitech MX Keys Mini

Robot automatisé en **Python** permettant de surveiller l'évolution des prix du clavier **Logitech MX Keys Mini** (versions Noir Graphite et Rose) sur Coolblue.be, avec envoi d'alertes push instantanées sur iPhone.

---

## 🎯 Objectif du projet

Éviter de vérifier manuellement les pages produits plusieurs fois par jour en déléguant la surveillance à un script exécuté automatiquement dans le cloud. Dès que le tarif de l'un des modèles passe sous un seuil prédéfini (**60,00 €**), une notification contenant le prix et le lien direct vers l'offre est envoyée sur mobile.

---

## 🏗️ Architecture & Fonctionnement

Le système repose sur trois briques légères, gratuites et 100 % autonomes :

1. **Extraction des données (`check_price.py`)**
   * Le script interroge les pages produits via `requests` et analyse le code HTML avec `BeautifulSoup4`.
   * Il extrait le tarif exact à partir des balises de données structurées **JSON-LD** (`application/ld+json`), garantissant une lecture fiable sans dépendre de la mise en page visuelle.
2. **Automatisation Cloud (`.github/workflows/surveillance.yml`)**
   * Un workflow **GitHub Actions** exécute le script toutes les 5 heures grâce à une tâche planifiée (`cron: '0 */5 * * *'`), ainsi qu'à la demande via `workflow_dispatch`.
3. **Alertes Push iOS (`ntfy.sh`)**
   * Si le prix détecté est inférieur ou égal à `BUDGET_MAX`, une requête HTTP `POST` est envoyée vers un canal privé **ntfy**, déclenchant une notification push immédiate sur iPhone.

---

## 🛠️ Stack technique

* **Langage :** Python 3.11
* **Bibliothèques :** `requests`, `beautifulsoup4`, `json`
* **CI/CD & Hébergement :** GitHub Actions (runner `ubuntu-latest`)
* **Notifications :** API REST [ntfy.sh](https://ntfy.sh) (application iOS)

---

## 📂 Structure du dépôt

```text
suivi-clavier/
├── .github/
│   └── workflows/
│       └── surveillance.yml   # Planification automatique toutes les 5 heures
├── check_price.py             # Script de récupération des prix et d'envoi d'alertes
└── README.md                  # Documentation du projet

```

---

## ⚙️ Configuration

Les paramètres principaux se modifient directement en tête du fichier `check_price.py` :

```python
BUDGET_MAX = 60.00                  # Seuil de déclenchement de l'alerte (en euros)
NTFY_TOPIC = "votre-canal-prive"    # Nom du topic configuré dans l'application ntfy

```

Pour modifier la fréquence d'exécution, ajuster l'expression cron dans `.github/workflows/surveillance.yml` :

```yaml
on:
  schedule:
    - cron: '0 */5 * * *'  # Exécution toutes les 5 heures

```

---

## ⚙️ Protection des informations sensibles (GitHub Secrets)
Afin de ne pas exposer le nom du canal privé ntfy en clair dans un dépôt public :
Le nom du canal est stocké dans Settings > Secrets and variables > Actions sous le nom NTFY_TOPIC.
Le workflow .github/workflows/surveillance.yml injecte ce secret uniquement au moment de l'exécution du script :

- name: Lancer le script
        env:
          NTFY_TOPIC: ${{ secrets.NTFY_TOPIC }}
        run: python check_price.py
  
---

## 📝 Retour d'expérience (Notes de conception)

* **Gestion des protections anti-bot :** Une première version ciblant Amazon avec `requests` puis un navigateur headless (`Playwright`) s'est heurtée au filtrage des adresses IP cloud. Le basculement vers **Coolblue.be** et l'exploitation des données structurées **JSON-LD** a permis de réduire le temps d'exécution à ~7 secondes tout en éliminant les faux positifs.

```

<ElicitationsGroup message="Souhaites-tu personnaliser un élément de ce README ?">
  <Elicitation label="Ajouter un badge de statut GitHub Actions" query="Comment ajouter un badge vert officiel en haut du README qui affiche en direct si la dernière vérification a réussi ?"/>
  <Elicitation label="Traduire le README en anglais" query="Génère la version anglaise de ce README.md pour toucher un public international sur GitHub."/>
</ElicitationsGroup>

```
