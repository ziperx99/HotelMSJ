# Modules et librairies
from uuid import uuid4
from sqlalchemy import create_engine, select
from sqlalchemy.exc import InterfaceError, SQLAlchemyError
from sqlalchemy.orm import Session
from modele.chambre import Chambre
from modele.reservation import Reservation
from modele.usager import Usager
from DTO.rechercher_reservation_dto import RechercherReservationDTO
from DTO.reservation_dto import ReservationDTO
from DTO.creer_reservation_dto import CreerReservationDTO
from decimal import Decimal


# Configuration du moteur de base de données
engine = create_engine(
    'mssql+pyodbc://localhost\\SQLEXPRESS/Hotel?driver=ODBC+Driver+18+for+SQL+Server',
    connect_args={"TrustServerCertificate": "yes"},
    use_setinputsizes=False
)

# Validation du prix quotidien selon le type de chambre
def valider_prix_jour(prix_jour, chambre: Chambre):

    if chambre is None or chambre.type_chambre is None:
        raise ValueError("Le type de chambre est introuvable.")

    prix_plancher = chambre.type_chambre.prix_plancher
    prix_plafond = chambre.type_chambre.prix_plafond

    prix_jour = Decimal(str(prix_jour))

    # Vérification du prix minimum
    if prix_jour < prix_plancher:
        raise ValueError(
            f"Le prix quotidien doit être supérieur ou égal à {prix_plancher:.2f} $."
        )

    # Vérification du prix maximum
    if prix_plafond is not None and prix_jour > prix_plafond:
        raise ValueError(
            f"Le prix quotidien doit être inférieur ou égal à {prix_plafond:.2f} $."
        )

def creer_reservation(reservation: CreerReservationDTO | ReservationDTO):
    try:
        if isinstance(reservation, CreerReservationDTO):
            id_usager = reservation.id_usager
            numero_chambre = reservation.numero_chambre
        else:
            id_usager = reservation.usager.id_usager
            numero_chambre = reservation.chambre.numero_chambre

        with Session(engine) as session:
            stmt1 = select(Usager).where(Usager.id_usager == id_usager)
            usagerSelect = session.execute(stmt1).scalar_one_or_none()

            #Validation de l'existence de l'usager
            if usagerSelect is None:
                raise ValueError("L'usager n'existe pas.")

            stmt2 = select(Chambre).where(Chambre.numero_chambre == numero_chambre)
            chambreSelect = session.execute(stmt2).scalar_one_or_none()

            # Validation de l'existence de la chambre
            if chambreSelect is None:
                raise ValueError("La chambre n'existe pas.")

            # Validation du prix quotidien selon le type de chambre
            valider_prix_jour(reservation.prix_jour, chambreSelect)

            nouvelleReservation = Reservation(
                id_reservation = uuid4(),
                date_debut_reservation = reservation.date_debut_reservation,
                date_fin_reservation = reservation.date_fin_reservation,
                prix_jour = reservation.prix_jour,
                info_reservation = reservation.info_reservation,
                usager = usagerSelect,
                chambre = chambreSelect
            )

            session.add(nouvelleReservation)
            session.commit()

            return ReservationDTO(nouvelleReservation)

    except InterfaceError as e:
            print(f"Erreur de connexion à la base de données. Vérifier l'URL du pilote de connexion.: {e}")
            raise

    except SQLAlchemyError as e:
            print(f"Une erreur est survenue avec la base de données : {e}")    
            raise e

def rechercher_reservation(criteres: RechercherReservationDTO):

    try:

        # Vérification des critères reçus
        if criteres is None:
            raise ValueError("Les critères de recherche sont obligatoires.")

        stmt = select(Reservation)

        if(criteres.id_reservation):
            stmt = stmt.where(Reservation.id_reservation == criteres.id_reservation)

        if(criteres.id_usager):
            stmt = stmt.where(Reservation.fk_id_usager == criteres.id_usager)

        if(criteres.id_chambre):
            stmt = stmt.where(Reservation.fk_id_chambre == criteres.id_chambre)

        if(criteres.nom):
            stmt = stmt.join(Usager).where(Usager.nom == criteres.nom)
            stmt = stmt.where(Usager.prenom == criteres.prenom)

        if(criteres.disponible_reservation is not None):
            stmt = stmt.join(Chambre).where(Chambre.disponible_reservation == criteres.disponible_reservation)

        if(criteres.date):
            stmt = stmt.where(Reservation.date_debut_reservation <= criteres.date)
            stmt = stmt.where(Reservation.date_fin_reservation >= criteres.date)

        reservations = []
        with Session(engine) as session:
            for reservation in session.execute(stmt).scalars():
                reservation.usager
                reservation.chambre
                reservations.append(ReservationDTO(reservation))

        return reservations 

    except ValueError as e:
        # Gestion des erreurs de validation
        raise

    except InterfaceError as e:
        # Gestion des erreurs de connexion à la base de données
        print(f"Erreur de connexion à la base de données : {e}")
        raise

    except SQLAlchemyError as e:
        # Gestion des erreurs SQLAlchemy
        print(f"Une erreur est survenue avec la base de données : {e}")
        raise


def supprimer_reservation(id_reservation):

    # Vérification qu'on a bien un ID
    if id_reservation is None:
        raise ValueError("L'identifiant de la réservation doit exister.")
    
    try:
        with Session(engine) as session:
            # Recherche de la réservation
            stmt = select(Reservation).where(
                Reservation.id_reservation == id_reservation
            )

            # Retourne la réservation trouvée ou None si elle n'existe pas
            reservation = session.execute(stmt).scalar_one_or_none()
            # Vérifier que la réservation existe
            if reservation is None:
                raise ValueError("La réservation n'existe pas.")
            
            # Supprimer la réservation de la session
            session.delete(reservation)
            # Enregistrer la suppression dans la BD
            session.commit()
    
    except InterfaceError as e:
        print(f"Erreur de connexion à la base de données : {e}")
        raise
    except SQLAlchemyError as e:
        print(f"Une erreur est survenue avec la base de données : {e}")
        raise
    
    
def modifier_reservation(reservation: ReservationDTO, id_client=None):
        
    try:
        
        # Ouverture d'une session SQLAlchemy
        with Session(engine) as session:
            
            # Recherche de la réservation existante
            stmt = select(Reservation).where(
                Reservation.id_reservation == reservation.id_reservation
            )
            reservation_existante = session.execute(stmt).scalar_one_or_none()

            if reservation_existante is None:
                raise ValueError("La réservation n'existe pas.")

            # Vérifier que la réservation appartient au client connecté
            if id_client is not None:
                if reservation_existante.fk_id_usager != id_client:
                    raise PermissionError(
                        "Vous ne pouvez pas modifier la réservation d'un autre client."
                    )

            # Mettre à jour les champs de la réservation existante avec les nouvelles valeurs
            reservation_existante.date_debut_reservation = reservation.date_debut_reservation
            reservation_existante.date_fin_reservation = reservation.date_fin_reservation
            reservation_existante.info_reservation = reservation.info_reservation

            # Modification de la chambre
            if reservation.chambre is not None:

                stmt_chambre = select(Chambre).where(
                    Chambre.numero_chambre == reservation.chambre.numero_chambre
                )

                nouvelle_chambre = session.execute(stmt_chambre).scalar_one_or_none()

                if nouvelle_chambre is None:
                    raise ValueError("La chambre demandée n'existe pas.")

                reservation_existante.chambre = nouvelle_chambre

            # Validation du prix quotidien selon le type de chambre
            valider_prix_jour(
                reservation.prix_jour,
                reservation_existante.chambre
            )

            # Modification du prix quotidien
            reservation_existante.prix_jour = reservation.prix_jour

            # Seul un administrateur peut modifier le propriétaire
            if id_client is None and reservation.usager is not None:

                stmt_usager = select(Usager).where(Usager.id_usager == reservation.usager.id_usager)
                nouvel_usager = session.execute(stmt_usager).scalar_one_or_none()

                if nouvel_usager is None:
                    raise ValueError("L'usager demandé n'existe pas.")

                reservation_existante.usager = nouvel_usager

            # Enregistrer les modifications dans la BD
            session.commit()

    except InterfaceError as e:
        # Gestion des erreurs de connexion à la base de données
        print(f"Erreur de connexion à la base de données : {e}")
        raise
    
    except SQLAlchemyError as e:
        # Gestion des erreurs SQLAlchemy
        print(f"Une erreur est survenue avec la base de données : {e}")
        raise
    
    except ValueError as e:
        # Gestion des erreurs de valeur
        print(e)
        raise