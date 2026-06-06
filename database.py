import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

# 1. On force la lecture du fichier .env
load_dotenv()

# 2. On récupère l'URL
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL")

# 3. Le Radar pour vérifier où le code pointe
print("🎯 CIBLE DU SERVEUR :", SQLALCHEMY_DATABASE_URL)

# 4. Création du moteur
engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()