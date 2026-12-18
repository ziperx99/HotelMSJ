# Modules et librairies
from uuid import UUID
from pydantic import BaseModel, Field, field_validator
from modele.usager import Usager


class UsagerDTO(BaseModel):
    id_usager: UUID
    prenom: str = Field(max_length=50, custom_error='prenom a une limite de 50 caractères')
    nom: str = Field(max_length=50, custom_error='nom a une limite de 50 caractères')
    adresse: str = Field(max_length=100, custom_error='adresse a une limite de 100 caractères')
    mobile: str = Field(max_length=15, custom_error='mobile a une limite de 15 caractères')
    username: str = Field(max_length=20, custom_error='username a une limite de 20 caractères')
    mot_de_passe: str = Field(max_length=60, custom_error='mot_de_passe a une limite de 60 caractères')
    admin: bool

    @field_validator("prenom", "nom", "adresse", "mobile", "mot_de_passe", mode="before")
    @classmethod
    def valider_champs_obligatoires(cls, valeur):
        if valeur is None or str(valeur).strip() == "":
            raise ValueError("Ce champ ne peut pas être vide.")
        return valeur

    @field_validator("id_usager", mode="before")
    @classmethod
    def verifier_id_usager(cls, valeur):
        try:
            uuid = UUID(str(valeur))
            if len(str(valeur)) != 36:
                raise ValueError()
            return uuid
        except (ValueError, TypeError, AttributeError):
            raise ValueError("L'ID usager doit être un UUID valide de 36 caractères.")

    @field_validator("mobile")
    @classmethod
    def valider_mobile(cls, valeur):
        chiffres = valeur
        # Retirer les caractères de présentation
        for caractere in ["-", " ", "(", ")"]:
            chiffres = chiffres.replace(caractere, "")
        # Vérifier qu'il reste exactement 10 chiffres
        if len(chiffres) != 10 or not chiffres.isascii() or not chiffres.isdigit():
            raise ValueError('Le numéro de téléphone doit contenir 10 chiffres.')
        # Conserver un format uniforme
        return f"{chiffres[:3]}-{chiffres[3:6]}-{chiffres[6:]}"

    def __init__(self, usager: Usager = None, **kwargs):

        if usager is not None:
            super().__init__(
                id_usager=usager.id_usager,
                prenom=usager.prenom,
                nom=usager.nom,
                adresse=usager.adresse,
                mobile=usager.mobile,
                username=usager.username,
                mot_de_passe=usager.mot_de_passe,
                admin=bool(usager.admin)
            )

        else:
            super().__init__(**kwargs)

# DTO pour la modification des informations personnelles
class ModifierProfilDTO(BaseModel):

    prenom: str = Field(max_length=50)
    nom: str = Field(max_length=50)
    adresse: str = Field(max_length=100)
    mobile: str = Field(max_length=15)
    mot_de_passe: str | None = Field(default=None, max_length=60)

    # Refuser les champs supplémentaires
    model_config = {"extra": "forbid"}