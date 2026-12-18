
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from Terrain import Terrain, Case

class TestTerrain(unittest.TestCase):

    def test_chargement(self):
        t = Terrain()
        with TemporaryDirectory() as dossier:
            fichier = Path(dossier) / "terrain.txt"
            fichier.write_text("E~C\n~ ", encoding="utf-8")
            t.charger(fichier)
            self.assertEqual((t.hauteur, t.largeur), (2, 3))
            self.assertEqual(t.cases, [[Case.ENTREE, Case.VIDE, Case.CLIENT],
                                       [Case.VIDE, Case.OBSTACLE, Case.OBSTACLE]])
            self.assertEqual(t.get_clients(), [(0, 2)])
            # Un second chargement remplace les anciennes cases.
            fichier.write_text("E", encoding="utf-8")
            t.charger(fichier)
            self.assertEqual(t.cases, [[Case.ENTREE]])

    def test_get_entree(self):
        t = Terrain()
        t.cases = [
                [Case.VIDE, Case.VIDE, Case.ENTREE],
                [Case.CLIENT, Case.CLIENT, Case.CLIENT],
        ]
        entree = t.get_entree()
        self.assertIsNotNone(entree)
        self.assertEqual(entree[0], 0)
        self.assertEqual(entree[1], 2)

    def test_accesseur(self):
        t = Terrain()
        t.cases = [
                [Case.ENTREE, Case.VIDE, Case.VIDE],
                [Case.CLIENT, Case.CLIENT, Case.CLIENT],
        ]
        self.assertEqual(t[0][0], Case.ENTREE)
        self.assertEqual(t[0][1], Case.VIDE)
        self.assertEqual(t[1][2], Case.CLIENT)

    def test_entree_absente(self):
        self.assertEqual(Terrain().get_entree(), (-1, -1))

    def test_clients(self):
        t = Terrain()
        t.cases = [[Case.CLIENT, Case.VIDE], [Case.CLIENT, Case.CLIENT]]
        self.assertEqual(t.get_clients(), [(0, 0), (1, 0), (1, 1)])

if __name__ == "__main__":
    unittest.main()

