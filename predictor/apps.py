from django.apps import AppConfig
import os
from django.conf import settings
import tensorflow as tf

class PredictorConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'predictor'
    
    model = None 

    def ready(self):
        model_path = os.path.join(settings.BASE_DIR, 'predictor', 'final_insurance_model.keras')
        
        # Load the model into memory
        if os.path.exists(model_path):
            PredictorConfig.model = tf.keras.models.load_model(model_path)
            print("✅ Machine Learning Model loaded into memory successfully!")
        else:
            print(f"⚠️ Warning: Could not find model at {model_path}")