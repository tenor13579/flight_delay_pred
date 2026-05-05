import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.models.flight_model import FlightDelayModel


@pytest.fixture(autouse=True)
def setup_model_for_tests():
    """Initialise le modèle dans app.state pour tous les tests."""
    if not hasattr(app.state, "model"):
        app.state.model = FlightDelayModel()
        app.state.model.load()  # Mode mock si pas de fichier .pkl
    yield


@pytest.fixture
def client():
    """Client HTTP pour tester l'API en mémoire."""
    return TestClient(app)


@pytest.fixture
def valid_flight_request():
    """Requête valide réutilisable dans tous les tests."""
    return {
        "airline": "AF",
        "origin": "CDG",
        "destination": "JFK",
        "scheduled_departure": "2026-06-15T14:30:00Z",
        "weather": "rainy"
    }
