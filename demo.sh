#!/bin/bash
echo "🚀 Flight Delay Predictor - Démo rapide"
echo "========================================"

echo -e "\n1️⃣  Healthcheck..."
curl -s http://localhost:8000/health | python -m json.tool

echo -e "\n2️⃣  Prédiction vol AF CDG→JFK..."
curl -s -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"airline":"AF","origin":"CDG","destination":"JFK","scheduled_departure":"2026-06-15T14:30:00Z","weather":"rainy"}' | python -m json.tool

echo -e "\n3️⃣  Requête invalide (airline trop long)..."
curl -s -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"airline":"INVALID","origin":"CDG","destination":"JFK","scheduled_departure":"2026-06-15T14:30:00Z"}' | python -m json.tool

echo -e "\n✅ Démo terminée ! Voir /docs pour plus d'options."
