"""Comparer la stratégie optimisée avec un tracé direct de référence."""
from Terrain import Terrain, Case
from Reseau import Reseau
from Optimisation import construire


def statistiques(t, r):
    return (len(t.get_clients()), len(r.noeuds), len(r.arcs),
            sum(t[i][j] == Case.OBSTACLE for i, j in r.noeuds.values()),
            r.calculer_cout(t), r.valider_distribution(t))


if __name__ == "__main__":
    from StrategieReseau import StrategieReseauDirecte, StrategieReseauAuto

    for nom in ("t1", "t2"):
        t = Terrain()
        t.charger(f"terrains/{nom}.txt")
        r = Reseau()
        r.set_strategie(StrategieReseauDirecte())
        r.configurer(t)
        print(nom, "Direct :", statistiques(t, r))
        r.noeud_entree, r.noeuds, r.arcs = construire(t, t.get_entree(), 2)
        print(nom, "Pondéré :", statistiques(t, r))
        r.set_strategie(StrategieReseauAuto())
        r.configurer(t)
        print(nom, "Optimisé :", statistiques(t, r))
