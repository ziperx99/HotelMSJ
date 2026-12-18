from typing import Annotated
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from metier.chambre_metier import ChambreDTO, TypeChambreDTO, creer_chambre, get_chambre_par_numero, modifier_chambre, supprimer_chambre, creer_type_chambre, rechercher_type_chambre, modifier_type_chambre, supprimer_type_chambre
from DTO.chambre_dto import TypeChambreDTO
from DTO.usager_dto import UsagerDTO, ModifierProfilDTO
from DTO.rechercher_reservation_dto import RechercherReservationDTO
from DTO.creer_reservation_dto import CreerReservationDTO
from fastapi.middleware.cors import CORSMiddleware
from uuid import UUID
from pydantic import ValidationError
import uvicorn
from metier.usager_metier import (
    creer_usager, 
    get_usager_par_nom, 
    get_usager_par_id, 
    get_usager_par_username,
    get_usager_par_mobile,
    modifier_usager, 
    supprimer_usager
)
from metier.reservation_metier import (
    creer_reservation,
    rechercher_reservation,
    modifier_reservation,
    supprimer_reservation
)
from DTO.reservation_dto import ReservationDTO

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

@app.post("/token")
async def login(form_data: Annotated[OAuth2PasswordRequestForm, Depends()]):
    usager = get_usager_par_username(form_data.username)

    if usager is None:
        raise HTTPException(status_code=400, detail="Connexion impossible")

    if usager.mot_de_passe != form_data.password:
        raise HTTPException(status_code=400, detail="Connexion impossible")

    return {"access_token": str(usager.id_usager), "token_type": "bearer", "admin": usager.admin} 


async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]):
    try:
        id_usager = UUID(token)
        usager = get_usager_par_id(id_usager)

        if usager is None:
            raise ValueError()

        return usager

    except (ValueError, TypeError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"}
        )
    
# Vérification que l'usager connecté est un administrateur
async def get_current_admin(
    current_user: Annotated[UsagerDTO, Depends(get_current_user)]
):
    if not current_user.admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Vous devez être administrateur pour effectuer cette opération."
        )

    return current_user

# -------------- SECTION CHAMBRE ----------------

# Créer Chambre
@app.post("/creerChambre")
def read_item(chambre: ChambreDTO, current_user: Annotated[UsagerDTO, Depends(get_current_admin)]):
    try:
        return creer_chambre(chambre)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

# Get Chambre par numéro
@app.get("/chambres/{no_chambre}")
def read_item(no_chambre: int, current_user: Annotated[UsagerDTO, Depends(get_current_admin)]):
    try:
        chambre = get_chambre_par_numero(no_chambre)
        if chambre is None:
            raise HTTPException(status_code=404, detail="Aucune chambre trouvée pour ce numéro.")
        return chambre
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e)) from e

# Modifier Chambre
@app.post("/modifierChambre")
def read_item(chambre: ChambreDTO, current_user: Annotated[UsagerDTO, Depends(get_current_admin)]):
    try:
        return modifier_chambre(chambre)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e)) from e

# Supprimer Chambre
@app.delete("/supprimerChambre/{id_chambre}")
def read_item(id_chambre: UUID, current_user: Annotated[UsagerDTO, Depends(get_current_admin)]):
    try:
        return supprimer_chambre(id_chambre)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

# Créer Type Chambre
@app.post("/creerTypeChambre")
def read_item(type: TypeChambreDTO, current_user: Annotated[UsagerDTO, Depends(get_current_admin)]):
    try:
        return creer_type_chambre(type)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

# Rechercher Type Chambre
@app.get("/rechercherTypeChambre/{id_type_chambre}")
def read_item(id_type_chambre: UUID, current_user: Annotated[UsagerDTO, Depends(get_current_admin)]):
    try:
        return rechercher_type_chambre(id_type_chambre)
    except ValueError as e:
            raise HTTPException(status_code=404, detail=str(e))

# Modifier Type Chambre
@app.post("/modifierTypeChambre")
def read_item(type_chambre: TypeChambreDTO, current_user: Annotated[UsagerDTO, Depends(get_current_admin)]):
    try:
        return modifier_type_chambre(type_chambre)
    except ValueError as e:
            raise HTTPException(status_code=404, detail=str(e))

# Supprimer Type Chambre
@app.delete("/supprimerTypeChambre")
def read_item(id_type_chambre: UUID, current_user: Annotated[UsagerDTO, Depends(get_current_admin)]):
    try: 
        return supprimer_type_chambre(id_type_chambre)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

    
# -------------- SECTION USAGER ----------------
    
# Créer Usager
@app.post("/creerUsager")
def read_item(usager: UsagerDTO, current_user: Annotated[UsagerDTO, Depends(get_current_admin)]):
    try:
        return creer_usager(usager)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# Get Usager par Nom
@app.get("/usagers/nom/{nom}")
def read_item(nom: str, current_user: Annotated[UsagerDTO, Depends(get_current_admin)]):
    try:
        return get_usager_par_nom(nom)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

# Consulter les informations de l'usager connecté
@app.get("/usagers/moi")
def get_mon_profil(current_user: Annotated[UsagerDTO, Depends(get_current_user)]):

    return current_user.model_dump(exclude={"mot_de_passe"})

# Modifier les informations de l'usager connecté
@app.put("/usagers/moi")
def modifier_mon_profil(
    profil: ModifierProfilDTO,
    current_user: Annotated[UsagerDTO, Depends(get_current_user)]
):
    try:

        # Conserver le mot de passe actuel si aucun nouveau n'est fourni
        mot_de_passe = current_user.mot_de_passe

        if profil.mot_de_passe is not None and profil.mot_de_passe != "":
            mot_de_passe = profil.mot_de_passe

        # Conserver l'identité et le rôle de l'usager connecté
        usager = UsagerDTO(
            id_usager=current_user.id_usager,
            prenom=profil.prenom.strip(),
            nom=profil.nom.strip(),
            adresse=profil.adresse.strip(),
            mobile=profil.mobile,
            username=current_user.username,
            mot_de_passe=mot_de_passe,
            admin=current_user.admin
        )

        # Réutilisation de la fonction métier existante
        usager_modifie = modifier_usager(usager)

        return usager_modifie.model_dump(exclude={"mot_de_passe"})

    except ValidationError as e:
        raise HTTPException(
            status_code=422,
            detail=e.errors(include_input=False, include_context=False)
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

# Get Usager par ID
@app.get("/usagers/{id_usager}")
def read_item(id_usager: UUID, current_user: Annotated[UsagerDTO, Depends(get_current_admin)]):
    try:
        return get_usager_par_id(id_usager)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    

# Get Usager par téléphone
@app.get("/usagers/mobile/{mobile}")
def rechercher_usager_par_mobile(mobile: str, current_user: Annotated[UsagerDTO, Depends(get_current_admin)]):
    try:
        return get_usager_par_mobile(mobile)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# Modifier Usager
@app.post("/modifierUsager")
def read_item(usager: UsagerDTO, current_user: Annotated[UsagerDTO, Depends(get_current_admin)]):
    try:
        return modifier_usager(usager)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# Supprimer Usager
@app.delete("/supprimerUsager/{id_usager}")
def read_item(id_usager: UUID, current_user: Annotated[UsagerDTO, Depends(get_current_admin)]):
    try:
        return supprimer_usager(id_usager)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


# -------------- SECTION RÉSERVATION ----------------

# Créer Réservation
@app.post("/creerReservation")
def creer_reservation_api(reservation: CreerReservationDTO, current_user: Annotated[UsagerDTO, Depends(get_current_user)]):
    try:
        # Un client peut seulement créer une réservation pour lui-même
        if not current_user.admin:
            reservation.id_usager = current_user.id_usager

        return creer_reservation(reservation)

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

# Rechercher Réservation
@app.post("/rechercherReservation")
def rechercher_reservation_api(critere: RechercherReservationDTO, current_user: Annotated[UsagerDTO, Depends(get_current_user)]):
    try:
        # Un client peut seulement rechercher ses propres réservations
        if not current_user.admin:
            critere.id_usager = current_user.id_usager

        return rechercher_reservation(critere)

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

# Modifier Réservation
@app.post("/modifierReservation")
def modifier_reservation_api(reservation: ReservationDTO, current_user: Annotated[UsagerDTO, Depends(get_current_user)]):
    try:
        # Déterminer si une vérification du propriétaire est nécessaire
        id_client = None

        if not current_user.admin:
            id_client = current_user.id_usager

        modifier_reservation(reservation, id_client)

        return {"message": "Réservation modifiée avec succès."}

    except PermissionError as e:
        raise HTTPException(status_code=403, detail=str(e))

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
     
# Supprimer Réservation
@app.delete("/supprimerReservation/{id_reservation}")
def supprimer_reservation_api(id_reservation: UUID, current_user: Annotated[UsagerDTO, Depends(get_current_admin)]):
     try:
          supprimer_reservation(id_reservation)
          return{"message": "Réservation supprimée avec succès."}
     except ValueError as e:
          raise HTTPException(status_code=404, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
