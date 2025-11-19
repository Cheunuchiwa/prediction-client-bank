📊 Prédiction Clients Banque — Machine Learning API (FastAPI + Frontend)

Ce projet est une application complète permettant de prédire si un client bancaire acceptera une offre marketing (« yes » ou « no »).
Il repose sur :

FastAPI pour exposer l’API de prédiction

Un modèle Machine Learning pré-entraîné (scikit-learn pipeline)

Un frontend HTML/CSS/JS simple pour interagir avec l’API

Docker pour la containerisation backend + frontend

🚀 Fonctionnalités

Formulaire complet permettant de saisir toutes les caractéristiques d’un client

Envoi des données au backend via fetch()

Réponse instantanée du modèle : yes / no

CORS activé pour permettre la communication front ↔ API

Modèle sérialisé via pickle (model_finale.pkl)

Déploiement simple via Docker

🧠 Variables utilisées dans le modèle

Les principales variables incluent :

Âge

Job (profession)

Marital (statut marital)

Education (niveau d’éducation)

Default / Housing / Loan

Contact, Month, Day_of_week

Duration

Campaign_log (log-transform de campaign)

Contact_before (0 ou 1, transformation de pdays)

Has_previous (remplace previous par 0 ou 1)

Emp.var.rate / Cons.price.idx / Cons.conf.idx

Euribor3m / Nr.employed

Toutes les valeurs catégorielles conservent leurs noms originaux pour correspondre au modèle.

📁 Structure du projet
projet_bank/
│── app.py
│── model/
│   └── model_finale.pkl
│── requirements.txt
│── Dockerfile
│── front.html
│── .env
└── README.md

▶️ Démarrage local
1️⃣ Installer l’environnement
pip install -r requirements.txt

2️⃣ Lancer l’API FastAPI
uvicorn app:app --reload


L’API sera disponible ici :
👉 http://127.0.0.1:8000/docs

3️⃣ Ouvrir le frontend

Il suffit d’ouvrir front.html dans un navigateur.

🐳 Déploiement Docker
1️⃣ Construire l’image
docker build -t projet_bank .

2️⃣ Lancer le conteneur
docker run -p 8000:8000 projet_bank


L’API sera accessible via http://localhost:8000.

➡️ Pour le frontend, utilisez un serveur statique (ou ajouter un deuxième conteneur si souhaité).

🔧 API Endpoints
POST /predict

Envoie les caractéristiques du client et retourne :

{
  "prediction": "yes" 
}

🌐 Déploiement (Docker + Frontend)

Si tu souhaites containeriser backend + frontend, il suffit d'ajouter :

un Nginx container pour servir front.html

un docker-compose.yaml

👉 Je peux te générer ces fichiers sur demande.

📄 Licence

Projet libre d’utilisation pour l’apprentissage et l’expérimentation.
