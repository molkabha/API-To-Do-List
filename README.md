To-Do List API
API REST moderne et performante pour la gestion de tâches, développée avec FastAPI et PostgreSQL.

Fonctionnalités principales
CRUD complet sur les tâches : création, lecture, mise à jour, suppression

Intégration SQLAlchemy ORM avec PostgreSQL

Validation stricte des données via Pydantic

Documentation automatique et interactive (Swagger UI & ReDoc)

Tests automatisés avec Pytest, couverture de tests incluse

Gestion simple des erreurs avec retours HTTP standards

Installation et Configuration
1. Cloner le dépôt
bash
Copier le code
git clone <URL_DU_DEPOT>
cd todo-api
2. Créer et activer un environnement virtuel
bash
Copier le code
python -m venv venv
# Linux / MacOS
source venv/bin/activate
# Windows
venv\Scripts\activate
3. Installer les dépendances
bash
Copier le code
pip install -r requirements.txt
4. Configurer la base de données
Installer et configurer PostgreSQL

Créer une base de données dédiée

Modifier la variable DATABASE_URL dans main.py ou .env pour pointer vers votre base (exemple postgresql://user:password@localhost/dbname)

Lancer l’application
bash
Copier le code
uvicorn main:app --reload
L’API sera disponible sur : http://127.0.0.1:8000

Documentation Interactive
Swagger UI (API Explorer) : http://127.0.0.1:8000/docs

ReDoc (Documentation lisible) : http://127.0.0.1:8000/redoc

Endpoints Disponibles
Méthode	URL	Description
POST	/tasks	Créer une nouvelle tâche
GET	/tasks	Récupérer toutes les tâches
GET	/tasks/{id}	Récupérer une tâche par ID
PUT	/tasks/{id}	Mettre à jour une tâche
DELETE	/tasks/{id}	Supprimer une tâche

Exemple d’utilisation
Créer une tâche

http
Copier le code
POST /tasks
Content-Type: application/json

{
  "title": "Faire les courses",
  "description": "Acheter du pain et du lait"
}
Mettre à jour une tâche

http
Copier le code
PUT /tasks/1
Content-Type: application/json

{
  "title": "Faire les courses",
  "completed": true
}
Tests Automatisés
Lancer les tests :

bash
Copier le code
pytest
Lancer les tests avec rapport de couverture :

bash
Copier le code
pytest --cov=.
Générer un rapport HTML des tests (avec pytest-html installé) :

bash
Copier le code
pytest --html=rapport_tests.html
Structure du projet
bash
Copier le code
todo-api/
├── main.py             # Application principale FastAPI
├── models.py           # Définition des modèles SQLAlchemy
├── schemas.py          # Schémas Pydantic pour validation/serialisation
├── database.py         # Configuration de la base de données
├── test_main.py        # Tests automatisés Pytest
├── requirements.txt    # Dépendances Python
├── README.md           # Documentation projet
└── .gitignore          # Fichiers ignorés par Git
Technologies utilisées
FastAPI : Framework web asynchrone, rapide et moderne

SQLAlchemy : ORM puissant pour Python

PostgreSQL : Base de données relationnelle robuste

Pydantic : Validation et sérialisation des données

Pytest : Tests unitaires et d’intégration

Uvicorn : Serveur ASGI performant