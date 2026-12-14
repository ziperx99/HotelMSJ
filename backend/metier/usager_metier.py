# Modules et librairies
from uuid import uuid4
from sqlalchemy import create_engine, select, func
from sqlalchemy.exc import InterfaceError, SQLAlchemyError
from sqlalchemy.orm import Session
from DTO.usager_dto import UsagerDTO
from modele.usager import Usager
from modele.reservation import Reservation


# Configuration du moteur de base de données
engine = create_engine(
    'mssql+pyodbc://localhost\\SQLEXPRESS/Hotel?driver=ODBC+Driver+18+for+SQL+Server',
    connect_args={"TrustServerCertificate": "yes"},
    use_setinputsizes=False
)


def creer_usager(usager: UsagerDTO):

    try:
        # Validations
        if usager.prenom is None or usager.prenom.strip() == "":
            raise ValueError("Le prénom doit exister.")

        if usager.nom is None or usager.nom.strip() == "":
            raise ValueError("Le nom doit exister.")

        if usager.adresse is None or usager.adresse.strip() == "":
            raise ValueError("L'adresse doit exister.")

        if usager.mobile is None or usager.mobile.strip() == "":
            raise ValueError("Le numéro de téléphone doit exister.")

        if usager.username is None or usager.username.strip() == "":
            raise ValueError("Le nom d'utilisateur doit exister.")

        with Session(engine) as session:
            stmt = select(Usager).where(Usager.username == usager.username)
            if session.execute(stmt).scalar_one_or_none() is not None:
                raise ValueError("Le nom d'utilisateur existe déjà.")
            session.close()

        if usager.mot_de_passe is None or usager.mot_de_passe.strip() == "":
            raise ValueError("Le mot de passe doit exister.")

        with Session(engine) as session:
            nouvelUsager = Usager(
                id_usager=uuid4(),
                prenom=usager.prenom,
                nom=usager.nom,
                adresse=usager.adresse,
                mobile=usager.mobile,
                username=usager.username,
                mot_de_passe=usager.mot_de_passe,
                admin=0
            )

            session.add(nouvelUsager)
            session.commit()

            return UsagerDTO(nouvelUsager)

    except InterfaceError as e:
        print(f"Erreur de connexion à la base de données. Vérifier l'URL du pilote de connexion.: {e}")    

    except SQLAlchemyError as e:
        print(f"Une erreur est survenue avec la base de données : {e}")    
        raise e
    
    else:
        print("Usager créée sans problème")


def get_usager_par_id(id_usager):

    try:
        if id_usager is None:
            raise ValueError(
                "L'identifiant de l'usager doit exister."
            )

        with Session(engine) as session:
            stmt = select(Usager).where(
                Usager.id_usager == id_usager
            )

            usager = session.execute(
                stmt
            ).scalar_one_or_none()

            if usager is None:
                raise ValueError(
                    "L'usager n'existe pas."
                )

            return UsagerDTO(usager)

    except InterfaceError as e:
        print(f"Erreur de connexion à la base de données. Vérifier l'URL du pilote de connexion.: {e}")    
    
    except SQLAlchemyError as e:
        print(f"Une erreur est survenue avec la base de données : {e}")    
        raise e  


def get_usager_par_nom(nom: str):
    
    # Vérifie qu'un nom a été donné. On refuse None, un chaîne vide ou juste des espaces
    if nom is None or nom.strip() == "":
        raise ValueError("Le nom de l'usager doit exister.")
    
    try:
        with Session(engine) as session:
            # Rechercher les usagers avec ce nom
            stmt = select(Usager).where(Usager.nom == nom.strip())

            # scalars().all() retourne une liste d'usagers
            usagers = session.execute(stmt).scalars().all()

            # Si aucun usager avec ce nom
            if len(usagers) == 0:
                raise ValueError("Aucun usager trouvé avec ce nom.")
            
            # Convertir les objets SQLAlchemy en DTO
            resultats = []
            for usager in usagers:
                resultats.append(UsagerDTO(usager))
            return resultats
        
    except InterfaceError as e:
        print(f"Erreur de connexion à la base de données. Vérifier l'URL du pilote de connexion.: {e}")     

    except SQLAlchemyError as e:
        print(f"Une erreur est survenue avec la base de données : {e}")
        raise e

def get_usager_par_username(username: str):
    
    # Vérifie qu'un username a été donné. On refuse None, un chaîne vide ou juste des espaces
    if username is None or username.strip() == "":
        raise ValueError("Le nom d'utilisateur doit exister.")
    
    try:
        with Session(engine) as session:

            stmt = select(Usager).where(Usager.username == username.strip())

            usager = session.execute(stmt).scalar_one_or_none()

            if usager is None:
                return None

            return UsagerDTO(usager)

    except InterfaceError as e:
        print(f"Erreur de connexion à la base de données. Vérifier l'URL du pilote de connexion.: {e}")     

    except SQLAlchemyError as e:
        print(f"Une erreur est survenue avec la base de données : {e}")
        raise e
    

# Ajout d'une fonction pour rechercher un usager par son numéro de téléphone pour répondre au besoin sur le site Web.    
def get_usager_par_mobile(mobile: str):

    if mobile is None or mobile.strip() == "":
        raise ValueError("Le numéro de téléphone doit exister.")

    chiffres = (mobile.replace("-", "").replace(" ", "").replace("(", "").replace(")", ""))

    if len(chiffres) != 10 or not chiffres.isdigit():
        raise ValueError("Le numéro de téléphone doit contenir 10 chiffres.")

    try:
        with Session(engine) as session:
            # Retirer les espaces, les tirets et les parenthères des numéros enregistrés
            mobile_normalise = Usager.mobile
            for caractere in ["-", " ", "(", ")"]:mobile_normalise = func.replace(mobile_normalise, caractere, "")

            stmt = select(Usager).where(mobile_normalise == chiffres)
            usagers = session.execute(stmt).scalars().all()

            if len(usagers) == 0:
                raise ValueError("Aucun usager trouvé avec ce numéro de téléphone.")

            return [UsagerDTO(usager) for usager in usagers]

    except SQLAlchemyError:
        raise


def modifier_usager(usager: UsagerDTO):

    if usager.id_usager is None:
        raise ValueError(
            "L'identifiant de l'usager doit exister."
        )

    if usager.prenom is None or usager.prenom.strip() == "":
        raise ValueError("Le prénom doit exister.")

    if usager.nom is None or usager.nom.strip() == "":
        raise ValueError("Le nom doit exister.")

    if usager.adresse is None or usager.adresse.strip() == "":
        raise ValueError("L'adresse doit exister.")

    if usager.mobile is None or usager.mobile.strip() == "":
        raise ValueError(
            "Le numéro de téléphone doit exister."
        )

    if usager.mot_de_passe is None or usager.mot_de_passe.strip() == "":
        raise ValueError(
            "Le mot de passe doit exister."
        )

    try:
        with Session(engine) as session:
            stmt = select(Usager).where(
                Usager.id_usager == usager.id_usager
            )

            usagerAModifier = session.execute(
                stmt
            ).scalar_one_or_none()

            if usagerAModifier is None:
                raise ValueError(
                    "L'usager n'existe pas."
                )

            usagerAModifier.prenom = usager.prenom
            usagerAModifier.nom = usager.nom
            usagerAModifier.adresse = usager.adresse
            usagerAModifier.mobile = usager.mobile
            usagerAModifier.mot_de_passe = usager.mot_de_passe

            session.commit()

            return UsagerDTO(usagerAModifier)

    except InterfaceError as e:
        print(f"Erreur de connexion à la base de données. Vérifier l'URL du pilote de connexion.: {e}")     
    
    except SQLAlchemyError as e:
        print(f"Une erreur est survenue avec la base de données : {e}")
        raise e
    
    
def supprimer_usager(id_usager):

    # Vérification de l'identifiant reçu
    if id_usager is None:
        raise ValueError("L'identifiant de l'usager doit exister.")

    try:

        # Ouverture d'une session SQLAlchemy
        with Session(engine) as session:

            # Recherche de l'usager à supprimer
            stmt = select(Usager).where(
                Usager.id_usager == id_usager
            )
            usagerASupprimer = (
                session.execute(stmt)
                .scalar_one_or_none()
            )

            # Vérification que l'usager existe
            if usagerASupprimer is None:
                raise ValueError("L'usager n'existe pas.")

            # Vérification que l'usager ne possède aucune réservation
            stmtReservation = select(Reservation).where(
                Reservation.fk_id_usager == id_usager
            )

            reservationExistante = (
                session.execute(stmtReservation)
                .scalar_one_or_none()
            )

            if reservationExistante is not None:
                raise ValueError(
                    "Impossible de supprimer l'usager puisqu'il possède une ou plusieurs réservations."
                )

            # Suppression de l'usager
            session.delete(usagerASupprimer)

            # Sauvegarde des modifications dans la base de données
            session.commit()

    except InterfaceError as e:
        # Gestion des erreurs de connexion à la base de données
        print(
            f"Erreur de connexion à la base de données. Vérifier l'URL du pilote de connexion.: {e}"
        )

    except SQLAlchemyError as e:
        # Gestion des erreurs SQLAlchemy
        print(f"Une erreur est survenue avec la base de données : {e}")
        raise e