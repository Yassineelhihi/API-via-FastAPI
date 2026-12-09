# Système de Gestion de Médiathèque
Application Web et API REST centralisant la gestion du catalogue d'ouvrages, des auteurs, des adhérents et du suivi des emprunts pour une médiathèque.

## 1. Choix d'architecture
L'application est découpée selon une séparation stricte des responsabilités :

* **Modélisation (`models.py`)** : Définition des entités de la base de données via SQLAlchemy 2.0 (`Author`, `Book`, `Member`, `Loan`).
* **Accès aux données (`repositories.py`)** : Utilisation du patron de conception *Repository*. Chaque entité dispose d'une classe dédiée (`AuthorRepository`, `BookRepository`, `MemberRepository`, `LoanRepository`) pour encapsuler les opérations de lecture et d'écriture, évitant ainsi d'intégrer des requêtes de base de données dans les routes HTTP.
* **Validation des flux (`schemas.py`)** : Schémas Pydantic permettant de filtrer les données entrantes. Validation de la forme des e-mails avec la bibliothèque `email_validator` et contrôle de la cohérence temporelle des emprunts via un validateur global.
* **API Web (`main.py`)** : Application FastAPI exposant les endpoints REST, gérant l'injection de dépendances (`get_db`) et renvoyant les codes d'erreur appropriés (`404` en cas de ressource introuvable, `400` en cas de règle métier non respectée).
* **Gestion du schéma (`alembic/`)** : Suivi de version et migrations incrémentales de la base relationnelle.

## 2. Prérequis
* Python 3.10 ou supérieur
* Outil de gestion de paquets `pip`

## 3. Installation des dépendances
1. Se placer à la racine du dossier du projet :
   ```bash
   cd mediatheque
   ```

2. Installer les dépendances :
   ```bash
   pip install -r requirements.txt
   ```

## 4. Configuration de la base de données et migrations
L'application utilise une base SQLite locale (`mediatheque.db`). Sa chaîne de connexion est configurée dans `database.py` ainsi que dans `alembic.ini`.

Pour appliquer les migrations et initialiser le schéma de données (incluant la création des tables et l'ajout de la colonne de classification par genre) :

```bash
alembic upgrade head
```

## 5. Chargement des données de test (Fixtures)
Pour réinitialiser et peupler la base de données avec un jeu d'essai complet (5 auteurs, 10 ouvrages, 5 adhérents et plusieurs emprunts représentatifs) :
```bash
python fixtures.py
```

## 6. Lancement de l'API 
Pour démarrer le serveur de développement local :
```bash
uvicorn main:app --reload
```

* **Point d'entrée de l'API :** `http://127.0.0.1:8000` ou `http://localhost:8000`
* **Documentation interactive (Swagger UI) :** `http://localhost:8000/docs` ou `http://127.0.0.1:8000/redoc`

