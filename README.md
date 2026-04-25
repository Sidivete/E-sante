# Plateforme E-Santé — Architecture Microservices & Prédiction ML

Plateforme médicale back-end dédiée à l'analyse et la prédiction du risque de cancer du sein, construite sur une architecture microservices sécurisée avec authentification JWT et modèle ML TensorFlow/Keras.

---

## Projet

Plateforme web back-end à destination des médecins, permettant de gérer des dossiers patients, soumettre des données de santé et obtenir une prédiction automatique du risque de cancer du sein via un modèle de Machine Learning. L'architecture microservices sépare les responsabilités entre un service d'authentification et un service médical, orchestrés via Docker Compose.

---

## Ce que j'ai construit

- Architecture microservices complète avec 2 services indépendants (Auth + Health) orchestrés via Docker Compose
- Service Auth en TypeScript/Hono : inscription et authentification des médecins, génération et rafraîchissement de tokens JWT, proxy vers le service Health
- Service Health en Python/FastAPI : gestion des dossiers patients, soumission et consultation des données de santé, déclenchement des prédictions ML
- Modèle ML de prédiction du risque de cancer du sein (TensorFlow/Keras + Scikit-learn) intégré directement dans le service Health
- Sécurité JWT : toutes les routes médicales sont protégées, le service Health n'est jamais exposé directement au client
- Double base de données : MariaDB pour les données d'authentification, MongoDB pour les données médicales et patients

---

## Architecture

```
Client
  └── HTTP → auth-api (port 3000)
                ├── /auth/*      → traité localement par Auth (MariaDB)
                └── /patients/*  → proxy sécurisé vers health-api
                                        └── MongoDB + modèle ML
```

---

## Stack

| Service | Technologie |
|---|---|
| Auth | TypeScript, Bun, Hono, TypeORM, MariaDB |
| Health | Python, FastAPI, Motor (async), MongoDB |
| ML | TensorFlow / Keras, Scikit-learn |
| Orchestration | Docker Compose |
| Sécurité | JWT (génération + rafraîchissement) |

---

## Endpoints

**Auth — public**

| Méthode | Route | Description |
|---|---|---|
| POST | /auth/register | Création d'un compte médecin |
| POST | /auth/login | Authentification + token JWT |
| POST | /auth/refresh | Rafraîchissement du token |

**Health — JWT obligatoire**

| Méthode | Route | Description |
|---|---|---|
| POST | /patients | Créer un patient |
| GET | /patients | Lister ses patients |
| GET | /patients/{id} | Détail d'un patient |
| POST | /patients/{id}/data | Soumettre des données de santé |
| GET | /patients/{id}/prediction | Consulter la prédiction |
| POST | /patients/{id}/prediction | Déclencher le calcul ML |

---

## Structure du projet

```
e-sante/
├── docker-compose.yml
├── auth/
│   ├── Dockerfile
│   └── src/
│       ├── controllers/auth.controller.ts
│       ├── middlewares/proxy.middleware.ts
│       └── utils/jwt.ts
└── health/
    ├── Dockerfile
    ├── requirements.txt
    └── src/
        ├── routes/patients.py
        ├── controllers/patients.py
        └── services/ml.py
```

---

## Lancement

```bash
git clone https://github.com/Sidivete/E-sante.git
cd E-sante
docker compose up --build
```

L'API Auth est disponible sur http://localhost:3000

---

## Auteur

Sidi Teyib BEDDY — ML Engineer | Data Engineer

[LinkedIn](https://linkedin.com/in/sidi-teyib) · [GitHub](https://github.com/Sidivete)
