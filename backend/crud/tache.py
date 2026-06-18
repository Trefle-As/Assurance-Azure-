from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from models.tache import Tache as TacheModel
from schemas.tache import Tache
from datetime import date

def createTache(t : Tache, data : Session):
    try:
        data_tache = TacheModel(
            nom=t.nom,
            prenom=t.prenom,
            date_naissance=t.date_naissance,
            profession=t.profession,
            telephone=t.telephone,
            email=t.email,
            mot_de_passe=t.mot_de_passe,  # Note: À hasher en production!
            dateCre=date.today(),
            dateEch=None,
            dateMaj=None
        )

         # Ajout et commit en base de données
        data.add(data_tache)
        data.commit()
        data.refresh(data_tache)
        
        return data_tache
    except SQLAlchemyError as e:
        data.rollback()
        raise e
    


def login(data: Session, email: str, mot_de_passe: str):
    
        return data.query(TacheModel).filter(
            TacheModel.email == email, 
            TacheModel.mot_de_passe == mot_de_passe
    ).first()






def updateTache(id : int, data : Session):
    pass

def getTache():
    pass

def getTache(d : int, data : Session):
    pass

def deleTache(d : int, data : Session):
    pass  