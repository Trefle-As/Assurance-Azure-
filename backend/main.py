from fastapi import FastAPI, Depends, HTTPException
from schemas.tache import Tache, UserInfo, UserInfo, UserLogin 
from sqlalchemy.orm import Session
from data.database import sessionLocal
import crud.tache

def get_data():
    data = sessionLocal()
    try:
        yield data
    finally:
        data.close()


app = FastAPI()

@app.get("/")
def AllTache(data : Session = Depends(get_data)):
    return {"Message qui va recuperer tout les taches"}

@app.get("/taches/{tache_id}")
def getTache(tache_id : int):
    return {"message" : f"recuperation des infos de la tache{tache_id}"}

@app.post("/taches/")
def createTache(t: Tache, data : Session = Depends(get_data)):
    crud.tache.createTache(t, data)


@app.post("/login", response_model=UserInfo)
def login(user_data: UserLogin, data: Session = Depends(get_data)):
    """Connexion simple avec email et mot de passe"""
    
    # Chercher l'utilisateur avec cet email et mot de passe
    user = crud.tache.login(
        data, 
        user_data.email, 
        user_data.mot_de_passe
    )

    if not user:
        raise HTTPException(
            status_code=401, 
            detail="Email ou mot de passe incorrect"
        )
    
    # Retourner les infos de l'utilisateur connecté
    return {
        "id": user.id,
        "nom": user.nom,
        "prenom": user.prenom,
        "email": user.email
    }










@app.put("/tache/{tache_id}")
def uplateTache(tache_id : int, t : Tache):
    return{"message" : f"je vais modifier la tache {tache_id}", "nouvelleValle": t}

@app.delete("/taches/{tache_id}")
def deleteTache(tache_id : int):
    return{"message" : f"je vais supprimer la tache {tache_id}"}