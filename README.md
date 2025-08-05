To-Do List API
API REST moderne et performante pour la gestion de tâches, développée avec FastAPI et PostgreSQL.

Fonctionnalités principales
CRUD complet sur les tâches : création, lecture, mise à jour, suppression

Intégration avec SQLAlchemy ORM pour une gestion fluide de la base de données PostgreSQL

Validation stricte des données via Pydantic

Documentation automatique et interactive avec Swagger UI et ReDoc

Tests automatisés avec Pytest, incluant rapport de couverture

Gestion simple et standardisée des erreurs avec codes HTTP appropriés

Installation & Configuration
1. Cloner le dépôt
bash
Copier le code
git clone <URL_DU_DEPOT>
cd todo-api
2. Créer et activer un environnement virtuel
Linux / MacOS :

bash
Copier le code
python -m venv venv
source venv/bin/activate
Windows :

bash
Copier le code
python -m venv venv
venv\Scripts\activate
3. Installer les dépendances
bash
Copier le code
pip install -r requirements.txt
4. Configurer la base de données
Installer et configurer PostgreSQL

Créer une base de données dédiée

Modifier la variable DATABASE_URL dans main.py ou dans un fichier .env pour pointer vers votre base, par exemple :

bash
Copier le code
postgresql://user:password@localhost/dbname
Lancement de l’application
bash
Copier le code
uvicorn main:app --reload
L’API sera accessible à l’adresse :
http://127.0.0.1:8000

Documentation interactive
Swagger UI (explorateur d’API) : http://127.0.0.1:8000/docs

ReDoc (documentation lisible) : http://127.0.0.1:8000/redoc

Endpoints disponibles
Méthode	URL	Description
POST	/tasks	Créer une nouvelle tâche
GET	/tasks	Récupérer toutes les tâches
GET	/tasks/{id}	Récupérer une tâche par ID
PUT	/tasks/{id}	Mettre à jour une tâche
DELETE	/tasks/{id}	Supprimer une tâche

Exemples d’utilisation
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
Tests automatisés
Lancer les tests
bash
Copier le code
pytest
Lancer les tests avec rapport de couverture
bash
Copier le code
pytest --cov=.
Générer un rapport HTML des tests (avec pytest-html installé)
bash
Copier le code
pytest --html=rapport_tests.html
Structure du projet
bash
Copier le code
todo-api/
├── main.py          # Application principale FastAPI
├── models.py        # Modèles SQLAlchemy
├── schemas.py       # Schémas Pydantic pour validation/serialisation
├── database.py      # Configuration base de données
├── test_main.py     # Tests automatisés Pytest
├── requirements.txt # Dépendances Python
├── README.md        # Documentation projet
└── .gitignore       # Fichiers ignorés par Git
Technologies utilisées
FastAPI : Framework web asynchrone, rapide et moderne

SQLAlchemy : ORM puissant pour Python

PostgreSQL : Base de données relationnelle robuste

Pydantic : Validation et sérialisation des données

Pytest : Tests unitaires et d’intégration

Uvicorn : Serveur ASGI performant

Améliorations possibles
Ajout d’authentification JWT et gestion utilisateurs

Pagination et filtrage des tâches

Gestion des migrations de base avec Alembic

Conteneurisation avec Docker

Intégration d’un pipeline CI/CD (GitHub Actions, GitLab CI…)
