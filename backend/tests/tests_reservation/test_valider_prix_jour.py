# Modules et librairies
import unittest
from decimal import Decimal
from modele.chambre import Chambre
from modele.type_chambre import TypeChambre
from metier.reservation_metier import valider_prix_jour


class TestValiderPrixJour(unittest.TestCase):

    def setUp(self):

        # Création d'un type de chambre King
        type_chambre = TypeChambre(
            nom_type="king",
            prix_plancher=Decimal("179.00"),
            prix_plafond=Decimal("299.00")
        )

        # Création d'une chambre de test
        self.chambre = Chambre(type_chambre=type_chambre)

    # Vérification d'un prix inférieur au prix plancher
    def test_prix_inferieur_au_plancher(self):

        with self.assertRaisesRegex(ValueError, "supérieur ou égal"):
            valider_prix_jour(150, self.chambre)

    # Vérification d'un prix supérieur au prix plafond
    def test_prix_superieur_au_plafond(self):

        with self.assertRaisesRegex(ValueError, "inférieur ou égal"):
            valider_prix_jour(350, self.chambre)

    # Vérification d'un prix égal au prix plancher
    def test_prix_egal_au_plancher(self):

        valider_prix_jour(179, self.chambre)

    # Vérification d'un prix égal au prix plafond
    def test_prix_egal_au_plafond(self):

        valider_prix_jour(299, self.chambre)


if __name__ == "__main__":
    unittest.main()