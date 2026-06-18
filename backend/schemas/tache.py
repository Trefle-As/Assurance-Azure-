from typing import Optional


from pydantic import BaseModel, EmailStr, Field
from datetime import date

class Tache(BaseModel):
    nom: str = Field(..., min_length=2, max_length=50, description="Nom de famille")
    prenom: str = Field(..., min_length=2, max_length=50, description="Prénom")
    date_naissance: str = Field(..., description="Date de naissance (format: YYYY-MM-DD)")
    profession: Optional[str] = Field(None, max_length=100, description="Profession")
    telephone: str = Field(..., description="Numéro de téléphone")
    email: EmailStr = Field(..., description="Adresse email")
    mot_de_passe: str = Field(..., min_length=8, max_length=100, description="Mot de passe")
    dateCre : date = date.today() 


class UserLogin(BaseModel):
        email: EmailStr
        mot_de_passe: str

class UserInfo(BaseModel):
    id: int
    nom: str
    prenom: str
    email: str
    
class Config:
        from_attributes = True