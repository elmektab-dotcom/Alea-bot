# Alea Telegram Bot

Bot simple pour le mouvement Alea.

## Fonctionnalités

- Message de bienvenue automatique quand quelqu’un rejoint le groupe
- Commandes :
  - `/start` — Accueil
  - `/manifeste` — Lien vers le manifeste
  - `/site` — Lien vers le site
  - `/groupe` — Lien du groupe Telegram
  - `/help` — Liste des commandes

## Déploiement gratuit (recommandé : Railway)

### 1. Créer un compte
Va sur [https://railway.app](https://railway.app) et crée un compte (avec GitHub c’est le plus simple).

### 2. Nouveau projet
- Clique sur **New Project**
- Choisis **Deploy from GitHub repo** (ou « Empty project » puis upload)

### 3. Variables d’environnement
Dans les settings du service, ajoute une variable :

| Clé       | Valeur              |
|-----------|---------------------|
| BOT_TOKEN | *ton token BotFather* |

### 4. Déployer
- Root Directory : laisse vide ou mets le dossier du bot
- Build Command : `pip install -r requirements.txt`
- Start Command : `python bot.py`

Une fois déployé, le bot restera en ligne en permanence.

## Important

- Le bot doit être **administrateur** du groupe pour voir les nouveaux membres et envoyer le message de bienvenue.
- Garde ton token secret.
