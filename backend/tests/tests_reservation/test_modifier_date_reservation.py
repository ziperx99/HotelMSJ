# Modules et librairies
import unittest
from datetime import datetime
from uuid import uuid4
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from modele.type_chambre import TypeChambre
from modele.chambre import Chambre
from modele.reservation import Reservation
from modele.usager import Usager
from DTO.chambre_dto import ChambreDTO
from DTO.rechercher_reservation_dto import RechercherReservationDTO
from DTO.reservation_dto import ReservationDTO
from DTO.usager_dto import UsagerDTO
from metier.chambre_metier import creer_chambre
from metier.reservation_metier import (
    creer_reservation,
    modifier_reservation,
    rechercher_reservation,
)
from metier.usager_metier import creer_usager


# Configuration du moteur de base de données
engine = create_engine(
    'mssql+pyodbc://localhost\\SQLEXPRESS/Hotel?driver=ODBC+Driver+18+for+SQL+Server',
    connect_args={"TrustServerCertificate": "yes"},
    use_setinputsizes=False
)


class TestModifierDateReservation(unittest.TestCase):

    def test_modifier_date_debut_reservation(self):

        # Variables utilisées pour le nettoyage des données de test
        reservationDTOCree = None
        usagerCree = None
        chambreCree = None

        try:

            # Création d'un usager de test
            usager = Usager(
                id_usager=uuid4(),
                prenom="TestDebugReservation",
                nom="TestNom",
                adresse="123 rue Test",
                mobile="514-555-9999",
                username="test_" + uuid4().hex[:10],
                admin=False,
                mot_de_passe="test123"
            )

            # Création d'un type de chambre valide
            typeChambre = TypeChambre(
                id_type_chambre="99EF51BF-5E86-47E6-A1A3-601B936D91F0",
                nom_type="king",
                prix_plancher=179.0,
                prix_plafond=299.0,
                description_chambre="Chambre avec lit king"
            )

            # Création d'une chambre de test
            chambre = Chambre(
                id_chambre=uuid4(),
                numero_chambre=9999,
                disponible_reservation=True,
                autre_informations=None,
                type_chambre=typeChambre
            )

            # Création de l'usager et de la chambre dans la base de données
            usagerCree = creer_usager(UsagerDTO(usager))
            chambreCree = creer_chambre(ChambreDTO(chambre))

            # Ouverture d'une session SQLAlchemy
            with Session(engine) as session:

                # Récupération des entités persistées
                usagerDB = session.get(Usager, usagerCree.id_usager)
                chambreDB = session.get(Chambre, chambreCree.idChambre)

                # Création d'une réservation de test
                reservation = Reservation(
                    id_reservation=uuid4(),
                    date_debut_reservation=datetime(2030, 10, 30),
                    date_fin_reservation=datetime(2030, 11, 5),
                    prix_jour=299.0,
                    info_reservation="Test création de réservation",
                    usager=usagerDB,
                    chambre=chambreDB
                )

                # Création de la réservation dans la base de données
                reservationDTOCree = creer_reservation(ReservationDTO(reservation))

            # Nouvelle date de début à appliquer à la réservation
            nouvelleDateDebut = datetime(2030, 11, 1)

            # Modification de la date de début uniquement
            reservationModifiee = reservationDTOCree
            reservationModifiee.date_debut_reservation = nouvelleDateDebut

            # Fonction métier
            modifier_reservation(reservationModifiee)

            # Recherche de la réservation modifiée
            criteres = RechercherReservationDTO(id_reservation=reservationDTOCree.id_reservation)

            reservations = rechercher_reservation(criteres)

            # Vérification des résultats de recherche
            self.assertIsNotNone(reservations)
            self.assertEqual(len(reservations), 1)

            # Récupération de la réservation trouvée
            reservationTrouvee = reservations[0]

            # Vérification que la date de début a été modifiée
            self.assertEqual(reservationTrouvee.date_debut_reservation, nouvelleDateDebut)

            # Vérification que la date de fin est demeurée inchangée
            self.assertEqual(reservationTrouvee.date_fin_reservation, datetime(2030, 11, 5))

            # Vérification que le prix par jour est demeuré inchangé
            self.assertEqual(reservationTrouvee.prix_jour, 299.0)

            # Vérification que les informations de réservation sont demeurées inchangées
            self.assertEqual(reservationTrouvee.info_reservation, "Test création de réservation")

        finally:

            # Ouverture d'une session SQLAlchemy
            with Session(engine) as session:

                try:

                    # Récupération de la réservation créée pour le test
                    if reservationDTOCree is not None:
                        reservation = session.get(Reservation, reservationDTOCree.id_reservation)

                        # Suppression de la réservation de test
                        if reservation is not None:
                            session.delete(reservation)
                            session.commit()

                finally:

                    # Récupération de l'usager de test
                    if usagerCree is not None:
                        usagerDB = session.get(Usager, usagerCree.id_usager)

                        # Suppression de l'usager de test
                        if usagerDB is not None:
                            session.delete(usagerDB)
                            session.commit()

                    # Récupération de la chambre de test
                    if chambreCree is not None:
                        chambreDB = session.get(Chambre, chambreCree.idChambre)

                        # Suppression de la chambre de test
                        if chambreDB is not None:
                            session.delete(chambreDB)
                            session.commit()
        
        
    def test_modifier_date_fin_reservation(self):
        
        # Variables utilisées pour le nettoyage des données de test
        reservationDTOCree = None
        usagerCree = None
        chambreCree = None

        try:

            # Création d'un usager de test
            usager = Usager(
                id_usager=uuid4(),
                prenom="TestDebugReservation",
                nom="TestNom",
                adresse="123 rue Test",
                mobile="514-555-9999",
                username="test_" + uuid4().hex[:10],
                admin=False,
                mot_de_passe="test123"
            )

            # Création d'un type de chambre valide
            typeChambre = TypeChambre(
                id_type_chambre="99EF51BF-5E86-47E6-A1A3-601B936D91F0",
                nom_type="king",
                prix_plancher=179.0,
                prix_plafond=299.0,
                description_chambre="Chambre avec lit king"
            )

            # Création d'une chambre de test
            chambre = Chambre(
                id_chambre=uuid4(),
                numero_chambre=9999,
                disponible_reservation=True,
                autre_informations=None,
                type_chambre=typeChambre
            )

            # Création de l'usager et de la chambre dans la base de données
            usagerCree = creer_usager(UsagerDTO(usager))
            chambreCree = creer_chambre(ChambreDTO(chambre))

            # Ouverture d'une session SQLAlchemy
            with Session(engine) as session:

                # Récupération des entités persistées
                usagerDB = session.get(Usager, usagerCree.id_usager)
                chambreDB = session.get(Chambre, chambreCree.idChambre)

                # Création d'une réservation de test
                reservation = Reservation(
                    id_reservation=uuid4(),
                    date_debut_reservation=datetime(2030, 10, 30),
                    date_fin_reservation=datetime(2030, 11, 5),
                    prix_jour=299.0,
                    info_reservation="Test création de réservation",
                    usager=usagerDB,
                    chambre=chambreDB
                )

                # Création de la réservation dans la base de données
                reservationDTOCree = creer_reservation(ReservationDTO(reservation))

            # Nouvelle date de fin à appliquer à la réservation
            nouvelleDateFin = datetime(2030, 11, 10)

            # Modification de la date de fin uniquement
            reservationModifiee = reservationDTOCree
            reservationModifiee.date_fin_reservation = nouvelleDateFin

            # Fonction métier
            modifier_reservation(reservationModifiee)

            # Recherche de la réservation modifiée
            criteres = RechercherReservationDTO(id_reservation=reservationDTOCree.id_reservation)

            reservations = rechercher_reservation(criteres)

            # Vérification des résultats de recherche
            self.assertIsNotNone(reservations)
            self.assertEqual(len(reservations), 1)

            # Récupération de la réservation trouvée
            reservationTrouvee = reservations[0]

            # Vérification que la date de fin a été modifiée
            self.assertEqual(reservationTrouvee.date_fin_reservation, nouvelleDateFin)

            # Vérification que la date de début est demeurée inchangée
            self.assertEqual(reservationTrouvee.date_debut_reservation, datetime(2030, 10, 30))

            # Vérification que le prix par jour est demeuré inchangé
            self.assertEqual(reservationTrouvee.prix_jour, 299.0)

            # Vérification que les informations de réservation sont demeurées inchangées
            self.assertEqual(reservationTrouvee.info_reservation, "Test création de réservation")

        finally:

            # Ouverture d'une session SQLAlchemy
            with Session(engine) as session:

                try:

                    # Récupération de la réservation créée pour le test
                    if reservationDTOCree is not None:
                        reservation = session.get(Reservation, reservationDTOCree.id_reservation)

                        # Suppression de la réservation de test
                        if reservation is not None:
                            session.delete(reservation)
                            session.commit()

                finally:

                    # Récupération de l'usager de test
                    if usagerCree is not None:
                        usagerDB = session.get(Usager, usagerCree.id_usager)

                        # Suppression de l'usager de test
                        if usagerDB is not None:
                            session.delete(usagerDB)
                            session.commit()

                    # Récupération de la chambre de test
                    if chambreCree is not None:
                        chambreDB = session.get(Chambre, chambreCree.idChambre)

                        # Suppression de la chambre de test
                        if chambreDB is not None:
                            session.delete(chambreDB)
                            session.commit()
        
    
    def test_modifier_date_debut_et_fin_reservation(self):
        
        # Variables utilisées pour le nettoyage des données de test
        reservationDTOCree = None
        usagerCree = None
        chambreCree = None

        try:

            # Création d'un usager de test
            usager = Usager(
                id_usager=uuid4(),
                prenom="TestDebugReservation",
                nom="TestNom",
                adresse="123 rue Test",
                mobile="514-555-9999",
                username="test_" + uuid4().hex[:10],
                admin=False,
                mot_de_passe="test123"
            )

            # Création d'un type de chambre valide
            typeChambre = TypeChambre(
                id_type_chambre="99EF51BF-5E86-47E6-A1A3-601B936D91F0",
                nom_type="king",
                prix_plancher=179.0,
                prix_plafond=299.0,
                description_chambre="Chambre avec lit king"
            )

            # Création d'une chambre de test
            chambre = Chambre(
                id_chambre=uuid4(),
                numero_chambre=9999,
                disponible_reservation=True,
                autre_informations=None,
                type_chambre=typeChambre
            )

            # Création de l'usager et de la chambre dans la base de données
            usagerCree = creer_usager(UsagerDTO(usager))
            chambreCree = creer_chambre(ChambreDTO(chambre))

            # Ouverture d'une session SQLAlchemy
            with Session(engine) as session:

                # Récupération des entités persistées
                usagerDB = session.get(Usager, usagerCree.id_usager)
                chambreDB = session.get(Chambre, chambreCree.idChambre)

                # Création d'une réservation de test
                reservation = Reservation(
                    id_reservation=uuid4(),
                    date_debut_reservation=datetime(2030, 10, 30),
                    date_fin_reservation=datetime(2030, 11, 5),
                    prix_jour=299.0,
                    info_reservation="Test création de réservation",
                    usager=usagerDB,
                    chambre=chambreDB
                )

                # Création de la réservation dans la base de données
                reservationDTOCree = creer_reservation(ReservationDTO(reservation))

            # Nouvelles dates à appliquer à la réservation
            nouvelleDateDebut = datetime(2030, 11, 1)
            nouvelleDateFin = datetime(2030, 11, 10)

            # Modification des dates uniquement
            reservationModifiee = reservationDTOCree
            reservationModifiee.date_debut_reservation = nouvelleDateDebut
            reservationModifiee.date_fin_reservation = nouvelleDateFin

            # Fonction métier
            modifier_reservation(reservationModifiee)

            # Recherche de la réservation modifiée
            criteres = RechercherReservationDTO(id_reservation=reservationDTOCree.id_reservation)
            reservations = rechercher_reservation(criteres)

            # Vérification des résultats de recherche
            self.assertIsNotNone(reservations)
            self.assertEqual(len(reservations), 1)

            # Récupération de la réservation trouvée
            reservationTrouvee = reservations[0]

            # Vérification que la date de début a été modifiée
            self.assertEqual(reservationTrouvee.date_debut_reservation, nouvelleDateDebut)

            # Vérification que la date de fin a été modifiée
            self.assertEqual(reservationTrouvee.date_fin_reservation, nouvelleDateFin)

            # Vérification que le prix par jour est demeuré inchangé
            self.assertEqual(reservationTrouvee.prix_jour, 299.0)

            # Vérification que les informations de réservation sont demeurées inchangées
            self.assertEqual(reservationTrouvee.info_reservation, "Test création de réservation")

        finally:

            # Ouverture d'une session SQLAlchemy
            with Session(engine) as session:

                try:

                    # Récupération de la réservation créée pour le test
                    if reservationDTOCree is not None:
                        reservation = session.get(Reservation, reservationDTOCree.id_reservation)

                        # Suppression de la réservation de test
                        if reservation is not None:
                            session.delete(reservation)
                            session.commit()

                finally:

                    # Récupération de l'usager de test
                    if usagerCree is not None:
                        usagerDB = session.get(Usager, usagerCree.id_usager)

                        # Suppression de l'usager de test
                        if usagerDB is not None:
                            session.delete(usagerDB)
                            session.commit()

                    # Récupération de la chambre de test
                    if chambreCree is not None:
                        chambreDB = session.get(Chambre, chambreCree.idChambre)

                        # Suppression de la chambre de test
                        if chambreDB is not None:
                            session.delete(chambreDB)
                            session.commit()