
from Terrain import Terrain, Case
from StrategieReseau import StrategieReseau, StrategieReseauAuto

class Reseau:
    def __init__(self):
        self.strat = StrategieReseauAuto()
        self.noeuds = {}
        self.arcs = []

        self.noeud_entree = -1

    def definir_entree(self, n: int) -> None:
        self.noeud_entree = n if type(n) is int and n in self.noeuds else -1

    def ajouter_noeud(self, n: int, coords: tuple[int, int]):
        if n >= 0:
            self.noeuds[n] = coords

    def ajouter_arc(self, n1: int, n2: int) -> None:
        if n1 > n2:
            tmp = n2
            n2 = n1
            n1 = tmp
        if n1 not in self.noeuds.keys() or n2 not in self.noeuds.keys():
            return
        if (n1, n2) not in self.arcs:
            self.arcs.append((n1, n2))

    def set_strategie(self, strat: StrategieReseau):
        self.strat = strat

    def valider_reseau(self) -> bool:
        if self.noeud_entree not in self.noeuds:
            return False
        # Un noeud correspond à une seule case distincte.
        for n, pos in self.noeuds.items():
            if (type(n) is not int or n < 0 or not isinstance(pos, tuple)
                    or len(pos) != 2 or any(type(c) is not int or c < 0 for c in pos)):
                return False
        if len(set(self.noeuds.values())) != len(self.noeuds):
            return False
        adjacence = {n: [] for n in self.noeuds}
        arcs_vus = set()
        for a, b in self.arcs:
            if a not in self.noeuds or b not in self.noeuds:
                return False
            if sum(abs(x - y) for x, y in zip(self.noeuds[a], self.noeuds[b])) != 1:
                return False
            arc = tuple(sorted((a, b)))
            if arc in arcs_vus:
                return False
            arcs_vus.add(arc)
            adjacence[a].append(b)
            adjacence[b].append(a)
        # Parcours en profondeur à partir de l'entrée électrique.
        visites = {self.noeud_entree}
        pile = [self.noeud_entree]
        while pile:
            n = pile.pop()
            for voisin in adjacence[n]:
                if voisin not in visites:
                    visites.add(voisin)
                    pile.append(voisin)
        return len(visites) == len(self.noeuds)

    def valider_distribution(self, t: Terrain) -> bool:
        if not self.valider_reseau() or t.get_entree() in (None, (-1, -1)):
            return False
        if self.noeuds[self.noeud_entree] != t.get_entree():
            return False
        if any(not (0 <= i < len(t.cases) and 0 <= j < len(t.cases[i]))
               for i, j in self.noeuds.values()):
            return False
        return set(t.get_clients()).issubset(set(self.noeuds.values()))

    def configurer(self, t: Terrain):
        self.noeud_entree, self.noeuds, self.arcs  = self.strat.configurer(t)

    def afficher(self) -> None:
        # TODO
        pass

    def afficher_avec_terrain(self, t: Terrain) -> None:
        for ligne, l in enumerate(t.cases):
            for colonne, c in enumerate(l):
                if (ligne, colonne) not in self.noeuds.values():
                    if c == Case.OBSTACLE:
                        print("X", end="")
                    if c == Case.CLIENT:
                        print("C", end="")
                    if c == Case.VIDE:
                        print("~", end="")
                    if c == Case.ENTREE:
                        print("E", end="")
                    else:
                        print(" ", end="")
                else:
                    if c == Case.OBSTACLE:
                        print("T", end="")
                    if c == Case.CLIENT:
                        print("C", end="")
                    if c == Case.VIDE:
                        print("+", end="")
                    if c == Case.ENTREE:
                        print("E", end="")
                    else:
                        print(" ", end="")
            print()

    def calculer_cout(self, t: Terrain) -> float:
        cout = 0
        for _ in self.arcs:
            cout += 1.5
        for n in self.noeuds.values():
            if t[n[0]][n[1]] == Case.OBSTACLE:
                cout += 2
            else:
                cout += 1
        return cout

