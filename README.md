cat > README.md << 'EOF'
# ✈️ Flight Delay Predictor API

> Microservice de prédiction de retard de vols — Lab 3 — Master AI Engineering

[![CI Pipeline](https://github.com/your-username/flight-delay-predictor-lab3/actions/workflows/ci.yml/badge.svg)](https://github.com/your-username/flight-delay-predictor-lab3/actions)
[![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Docker](https://img.shields.io/badge/docker-ready-blue?logo=docker)](https://www.docker.com/)

---

## 📋 Description

Cette API REST permet de prédire si un vol sera retardé en fonction de :
- La compagnie aérienne et les aéroports de départ/arrivée
- L'horaire de départ prévu
- Les conditions météorologiques simplifiées

Le service utilise un modèle de classification pré-entraîné (RandomForest/LogisticRegression) 
sérialisé avec `joblib`. En mode développement, un fallback "mock" garantit la fonctionnalité 
sans fichier de modèle réel.

### 🔗 Liens utiles
- **Documentation interactive** : `/docs` (Swagger UI) ou `/redoc`
- **Healthcheck** : `GET /health`
- **Prédiction** : `POST /predict`

---

## 🚀 Démarrage rapide

### Prérequis
- Docker & Docker Compose v2+ **OU** Python 3.10+

### Option A : Avec Docker (recommandé)
```bash
# Construire et lancer le service
docker compose up -d --build

# Tester l'API
curl http://localhost:8000/health
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"airline":"AF","origin":"CDG","destination":"JFK","scheduled_departure":"2026-06-15T14:30:00Z","weather":"rainy"}'

# Voir les logs
docker compose logs -f

# Arrêter
docker compose down