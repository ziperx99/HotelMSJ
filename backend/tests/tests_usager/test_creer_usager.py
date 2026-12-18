# Modules et librairies
import unittest
from uuid import uuid4
from sqlalchemy import create_engine, delete, select
from sqlalchemy.orm import Session
from modele.usager import Usager
from DTO.usager_dto import UsagerDTO
from metier.usager_metier import creer_usager


# Configuration du moteur de base de données
engine = create_engine(
    'mssql+pyodbc://localhost\\SQLEXPRESS/Hotel?driver=ODBC+Driver+18+for+SQL+Server',
    connect_args={"TrustServerCertificate": "yes"},
    use_setinputsizes=False
)


class TestCreerUsager(unittest.TestCase):

    def test_creer_usager(self):

        usager = Usager(
            id_usager=uuid4(),
            prenom="TestPrenom",
            nom="TestNom",
            adresse="123 rue Test",
            mobile="514-555-9999",
            username="test_" + uuid4().hex[:10],
            admin=False,
            mot_de_passe="test123"
        )

        usagerDTO = UsagerDTO(usager)

        usagerDTOCree = creer_usager(usagerDTO)

        self.assertIsNotNone(
            usagerDTOCree.id_usager
        )

        self.assertEqual(
            usagerDTOCree.prenom,
            "TestPrenom"
        )

        self.assertEqual(
            usagerDTOCree.nom,
            "TestNom"
        )

        self.assertEqual(
            usagerDTOCree.adresse,
            "123 rue Test"
        )

        self.assertEqual(
            usagerDTOCree.mobile.strip(),
            "514-555-9999"
        )

        self.assertEqual(
            usagerDTOCree.mot_de_passe.strip(),
            "test123"
        )

        # Vérifier que l'usager est dans la BD
        with Session(engine) as session:

            stmt = select(Usager).where(
                Usager.id_usager == usagerDTOCree.id_usager
            )

            usagerBD = session.execute(
                stmt
            ).scalar_one_or_none()

            self.assertIsNotNone(usagerBD)

        # Nettoyer la BD
        with Session(engine) as session:

            stmt = delete(Usager).where(
                Usager.id_usager == usagerDTOCree.id_usager
            )

            session.execute(stmt)
            session.commit()


    def test_creer_usager_prenom_vide(self):

        usager = Usager(
            id_usager=uuid4(),
            prenom="",
            nom="TestNom",
            adresse="123 rue Test",
            mobile="514-555-9999",
            username="test_" + uuid4().hex[:10],
            admin=False,
            mot_de_passe="test123"
        )

        with self.assertRaises(ValueError):
            creer_usager(UsagerDTO(usager))


    def test_creer_usager_nom_vide(self):

        usager = Usager(
            id_usager=uuid4(),
            prenom="TestPrenom",
            nom="",
            adresse="123 rue Test",
            mobile="514-555-9999",
            username="test_" + uuid4().hex[:10],
            admin=False,
            mot_de_passe="test123"
        )

        with self.assertRaises(ValueError):
            creer_usager(UsagerDTO(usager))


    def test_creer_usager_adresse_vide(self):

        usager = Usager(
            id_usager=uuid4(),
            prenom="TestPrenom",
            nom="TestNom",
            adresse="",
            mobile="514-555-9999",
            username="test_" + uuid4().hex[:10],
            admin=False,
            mot_de_passe="test123"
        )

        with self.assertRaises(ValueError):
            creer_usager(UsagerDTO(usager))


    def test_creer_usager_mobile_vide(self):

        usager = Usager(
            id_usager=uuid4(),
            prenom="TestPrenom",
            nom="TestNom",
            adresse="123 rue Test",
            mobile="",
            username="test_" + uuid4().hex[:10],
            admin=False,
            mot_de_passe="test123"
        )

        with self.assertRaises(ValueError):
            creer_usager(UsagerDTO(usager))


    def test_creer_usager_mot_de_passe_vide(self):

        usager = Usager(
            id_usager=uuid4(),
            prenom="TestPrenom",
            nom="TestNom",
            adresse="123 rue Test",
            mobile="514-555-9999",
            username="test_" + uuid4().hex[:10],
            admin=False,
            mot_de_passe=""
        )

        with self.assertRaises(ValueError):
            creer_usager(UsagerDTO(usager))


if __name__ == "__main__":
    unittest.main()