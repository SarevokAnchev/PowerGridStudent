import unittest
from Terrain import Terrain, Case
from Reseau import Reseau
from Optimisation import optimiser


class TestOptimisation(unittest.TestCase):
    def test_optimisation_cout(self):
        for nom, plafond in (("t1", 66.5), ("t2", 103.5)):
            with self.subTest(terrain=nom):
                t = Terrain()
                t.charger(f"terrains/{nom}.txt")
                entree = next((i, j) for i, ligne in enumerate(t.cases)
                              for j, case in enumerate(ligne) if case == Case.ENTREE)
                r = Reseau()
                r.noeud_entree, r.noeuds, r.arcs = optimiser(t, entree)
                self.assertTrue(r.valider_reseau())
                self.assertTrue(set(t.get_clients()).issubset(r.noeuds.values()))
                self.assertLessEqual(r.calculer_cout(t), plafond)


if __name__ == "__main__":
    unittest.main()
