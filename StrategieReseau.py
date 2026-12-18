
from Terrain import Terrain, Case

class StrategieReseau:
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        return -1, {}, []

class StrategieReseauManuelle(StrategieReseau):
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        # TODO
        return -1, {}, []

class StrategieReseauDirecte(StrategieReseau):
    """Tracé de référence : rejoindre chaque client depuis l'entrée."""
    def __init__(self, horizontal=True):
        self.horizontal = horizontal

    def configurer(self, t):
        entree = t.get_entree()
        if entree == (-1, -1):
            return -1, {}, []
        noeuds = {0: entree}
        ids = {entree: 0}
        arcs = set()
        for cible in t.get_clients():
            pos = entree
            while pos != cible:
                i, j = pos
                x, y = cible
                if j != y and (self.horizontal or i == x):
                    suivant = (i, j + (1 if y > j else -1))
                else:
                    suivant = (i + (1 if x > i else -1), j)
                u, v = suivant
                if not (0 <= u < len(t.cases) and 0 <= v < len(t.cases[u])):
                    break
                if suivant not in ids:
                    ids[suivant] = len(noeuds)
                    noeuds[ids[suivant]] = suivant
                arcs.add(tuple(sorted((ids[pos], ids[suivant]))))
                pos = suivant
        return 0, noeuds, sorted(arcs)


class StrategieReseauAuto(StrategieReseau):
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        # La stratégie directe fonctionne aussi avant la fusion de l'amélioration.
        direct = StrategieReseauDirecte().configurer(t)
        try:
            from importlib import import_module
            optimiser = import_module("Optimisation").optimiser
        except ModuleNotFoundError as erreur:
            if erreur.name != "Optimisation":
                raise
            return direct
        # Le module d'optimisation est apporté par le lot validation.
        autres = StrategieReseauDirecte(False).configurer(t)
        return optimiser(t, t.get_entree(), (direct, autres))
