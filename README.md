# Projet E-Santé



## Présentation

Plateforme Web Back End E-Santé dédiée à l'analyse et la prédiction du risque de cancer du sein.
Architecture microservices avec deux services indépendants : **Auth** et **Health**.

---

## Lancer le projet

```bash
docker compose up --build
```

---

## Services

| Service    | URL locale            | Description                        |
|------------|-----------------------|------------------------------------|
| auth-api   | http://localhost:3000 | Gateway + Auth (public)            |
| health-api | non exposé            | Patients + ML (privé)              |
| auth-db    | MariaDB :3306         | Base de données Auth               |
| health-db  | MongoDB :27017        | Base de données Health             |

---

## Endpoints

### Auth (public)

| Méthode | URL | Description |
|---------|-----|-------------|
| POST | /auth/register | Création d'un compte médecin |
| POST | /auth/login | Authentification + token JWT |
| POST | /auth/refresh | Rafraîchissement du token JWT |

### Health (privé — JWT obligatoire)

| Méthode | URL | Description |
|---------|-----|-------------|
| POST | /patients | Créer un patient |
| GET | /patients | Lister ses patients |
| GET | /patients/{id} | Détail d'un patient |
| POST | /patients/{id}/data | Soumettre des données de santé |
| GET | /patients/{id}/data | Consulter les données de santé |
| GET | /patients/{id}/prediction | Consulter la prédiction |
| POST | /patients/{id}/prediction | Déclencher le calcul de prédiction |

---

## Stack technologique

### Service Auth
- Langage : TypeScript
- Runtime : Bun
- Framework : Hono
- ORM : TypeORM
- Base de données : MariaDB

### Service Health
- Langage : Python
- Framework : FastAPI
- ODM : Motor (MongoDB async)
- Base de données : MongoDB
- ML : TensorFlow / Keras + scikit-learn

---

## Architecture

```
Client
  └── HTTP → auth-api (port 3000)
                ├── /auth/*     → traité par Auth
                └── /patients/* → proxy vers health-api (interne)
                                      └── MongoDB
```

---

## Structure du projet

```
e-sante/
├── docker-compose.yml
├── auth/
│   ├── Dockerfile
│   ├── package.json
│   ├── tsconfig.json
│   └── src/
│       ├── index.ts
│       ├── config/database.ts
│       ├── entities/User.ts
│       ├── controllers/auth.controller.ts
│       ├── routes/auth.routes.ts
│       ├── middlewares/proxy.middleware.ts
│       └── utils/
│           ├── jwt.ts
│           └── hash.ts
└── health/
    ├── Dockerfile
    ├── requirements.txt
    └── src/
        ├── main.py
        ├── config/database.py
        ├── models/
        │   ├── patient.py
        │   └── health_data.py
        ├── routes/patients.py
        ├── controllers/patients.py
        └── services/
            └── ml.py
```

---

## Utilisation de l'IA générative

L'IA générative a été utilisée à des fins de documentation et de vérification du code, conformément aux consignes du projet.