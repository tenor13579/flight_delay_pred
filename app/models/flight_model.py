import joblib
import logging
import random
from pathlib import Path
import pandas as pd

logger = logging.getLogger(__name__)


class FlightDelayModel:
    """Wrapper pour charger et utiliser le modèle de prédiction."""
    
    MODEL_PATH = Path(__file__).parent / "model.pkl"
    VERSION = "v1.0.0"
    
    def __init__(self):
        self._model = None
        self._loaded = False
    
    def load(self) -> bool:
        """Charge le modèle pré-entraîné. Fallback mock si fichier absent."""
        try:
            if self.MODEL_PATH.exists():
                self._model = joblib.load(self.MODEL_PATH)
                self._loaded = True
                logger.info("✅ Modèle chargé depuis model.pkl")
            else:
                logger.warning("⚠️ Fichier model.pkl non trouvé. Mode MOCK activé.")
                self._loaded = False
            return self._loaded
        except Exception as e:
            logger.error(f"❌ Erreur de chargement du modèle: {e}")
            return False
    
    def predict(self, features: pd.DataFrame) -> dict:
        """Retourne une prédiction. Utilise le mock si le modèle n'est pas chargé."""
        if not self._loaded or self._model is None:
            # Fallback pour développement/tests sans fichier .pkl
            prob = round(random.uniform(0.15, 0.95), 3)
            return {
                "prediction": "delayed" if prob > 0.5 else "on_time",
                "probability": prob,
                "estimated_delay_minutes": int(prob * 60) if prob > 0.5 else None,
            }
        
        # Prédiction réelle avec le modèle entraîné
        prob = float(self._model.predict_proba(features)[0][1])
        delay_pred = int(self._model.predict(features)[0])
        
        return {
            "prediction": "delayed" if delay_pred == 1 else "on_time",
            "probability": prob,
            "estimated_delay_minutes": int(prob * 60) if prob > 0.5 else None,
        }
    
    @property
    def is_loaded(self) -> bool:
        return self._loaded
