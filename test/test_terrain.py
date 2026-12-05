import io
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

# Permet de lancer ce fichier directement (bouton ▶ de VS Code) :
# les modules du projet se trouvent dans le dossier parent
RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)

try:
    import xmlrunner
except ImportError:  # module absent : on garde l'affichage unittest classique
    xmlrunner = None

from Terrain import Terrain, Case

class TestTerrain(unittest.TestCase):

    def test_chargement(self):
        t = Terrain()
        t.charger(os.path.join(RACINE, "terrains", "t1.txt"))
        self.assertEqual(t.largeur, 21)
        self.assertEqual(t.hauteur, 10)
        self.assertEqual(len(t.cases), 10)
        self.assertTrue(all(len(l) == 21 for l in t.cases))
        self.assertEqual(t[0][0], Case.VIDE)
        self.assertEqual(t[1][2], Case.OBSTACLE)
        self.assertEqual(t[9][17], Case.ENTREE)
        self.assertEqual(sorted(t.get_clients()), [(2, 10), (4, 17), (7, 6)])

    def test_chargement_rechargement(self):
        # Charger un second terrain remplace le premier
        t = Terrain()
        t.charger(os.path.join(RACINE, "terrains", "t1.txt"))
        t.charger(os.path.join(RACINE, "terrains", "t2.txt"))
        self.assertEqual(t.hauteur, 10)
        self.assertEqual(t.get_entree(), (5, 4))

    def test_chargement_sans_saut_de_ligne_final(self):
        # La dernière ligne ne doit pas perdre son dernier caractère, et les
        # lignes trop courtes sont complétées par des obstacles
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write("E~\n~C~")
            chemin = f.name
        try:
            t = Terrain()
            t.charger(chemin)
        finally:
            os.remove(chemin)
        self.assertEqual(t.largeur, 3)
        self.assertEqual(t.cases, [
            [Case.ENTREE, Case.VIDE, Case.OBSTACLE],
            [Case.VIDE, Case.CLIENT, Case.VIDE],
        ])

    def test_get_entree_absente(self):
        t = Terrain()
        t.cases = [[Case.VIDE, Case.CLIENT]]
        self.assertEqual(t.get_entree(), (-1, -1))

    def test_afficher(self):
        t = Terrain()
        t.cases = [[Case.ENTREE, Case.OBSTACLE], [Case.VIDE, Case.CLIENT]]
        sortie = io.StringIO()
        with redirect_stdout(sortie):
            t.afficher()
        self.assertEqual(sortie.getvalue(), "EX\n~C\n")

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

if __name__ == "__main__":
    if xmlrunner:
        unittest.main(testRunner=xmlrunner.XMLTestRunner(output=os.path.join(RACINE, "test-reports")))
    else:
        unittest.main()
