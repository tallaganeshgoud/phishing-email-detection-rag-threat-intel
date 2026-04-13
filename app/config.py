import os
class DevelopmentConfig:
    DEBUG = True
    SECRET_KEY = "dev-key"
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    GROQ_MODEL = "mixtral-8x7b-32768"

class ProductionConfig(DevelopmentConfig):
    DEBUG = False

  

