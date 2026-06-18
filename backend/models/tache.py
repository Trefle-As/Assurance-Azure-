from sqlalchemy import Column, Integer, String, Date
from data.database import Base




class Tache(Base):
    __tablename__ = "tache"  # Nom de la table en français ou anglais, mais clair
    
    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String(50), nullable=False)  # min_length géré par Pydantic plus tard
    prenom = Column(String(50), nullable=False)
    date_naissance = Column(Date, nullable=False)  # Type DATE de PostgreSQL
    profession = Column(String(100), nullable=True)  # Optionnel
    telephone = Column(String(20), nullable=False)  # Assez long pour +33...
    email = Column(String(100), unique=True, nullable=False, index=True)  # Unique ! important
    mot_de_passe = Column(String(255), nullable=False)  # Pour le hash, pas en clair !
    dateEch = Column(Date)
    dateCre = Column(Date)
    dateMaj = Column(Date)
   