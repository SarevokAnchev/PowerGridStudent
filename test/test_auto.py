import unittest
from Terrain import Terrain, Case
from Reseau import Reseau
from StrategieReseau import StrategieReseauDirecte


class TestAutoDirecte(unittest.TestCase):
    def configurer(self, cases):
        t = Terrain()
        t.cases = cases
        r = Reseau()
        r.set_strategie(StrategieReseauDirecte())
        r.configurer(t)
        return t, r

    def test_auto_sans_entree(self):
        _, r = self.configurer([])
        self.assertEqual((r.noeud_entree, r.noeuds, r.arcs), (-1, {}, []))

    def test_auto_sans_client(self):
        t, r = self.configurer([[Case.ENTREE]])
        self.assertEqual(r.noeuds, {0: (0, 0)})
        self.assertEqual(r.calculer_cout(t), 1.0)

    def test_auto_obstacle_necessaire(self):
        t, r = self.configurer([[Case.ENTREE, Case.OBSTACLE, Case.CLIENT]])
        self.assertEqual(r.arcs, [(0, 1), (1, 2)])
        self.assertEqual(r.calculer_cout(t), 7.0)

    def test_auto_reutilise_tronc(self):
        _, r = self.configurer([[Case.ENTREE, Case.VIDE, Case.CLIENT, Case.CLIENT]])
        self.assertEqual(len(r.noeuds), 4)
        self.assertEqual(len(r.arcs), 3)


if __name__ == "__main__":
    unittest.main()
