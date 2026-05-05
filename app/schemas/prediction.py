from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import Optional, Literal


class FlightRequest(BaseModel):
    """Données attendues en entrée."""
    airline: str = Field(..., min_length=2, max_length=3, description="Code IATA compagnie (ex: AF)")
    origin: str = Field(..., min_length=3, max_length=3, description="Code IATA aéroport départ")
    destination: str = Field(..., min_length=3, max_length=3, description="Code IATA aéroport arrivée")
    scheduled_departure: datetime = Field(..., description="Heure de départ (ISO 8601)")
    weather: Optional[Literal["clear", "cloudy", "rainy", "snowy", "stormy"]] = Field(
        default="clear", description="Conditions météo"
    )


class PredictionResponse(BaseModel):
    """Structure de la réponse renvoyée par l'API."""
    model_config = ConfigDict(protected_namespaces=())  # Désactive l'avertissement model_*
    
    prediction: Literal["on_time", "delayed"]
    probability: float = Field(..., ge=0.0, le=1.0)
    estimated_delay_minutes: Optional[int] = Field(default=None, ge=0)
    model_version: str = "v1.0.0"  # Maintenant autorisé grâce à ConfigDict
    request_id: str
    timestamp: datetime


class HealthResponse(BaseModel):
    """Réponse de l'endpoint /health."""
    status: str
    model_loaded: bool
    version: str
