from collections import deque
from Terrain import Terrain, Case

class StrategieReseau:
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        return -1, {}, []

class StrategieReseauManuelle(StrategieReseau):
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        entree = t.get_entree()
        if entree is None:
            return -1, {}, []
        clients = t.get_clients()
        if not clients:
            return 0, {0: entree}, []

        k = len(clients)
        INF = float("inf")

        def poids(v):
            return 2.5 + (1 if t[v[0]][v[1]] == Case.OBSTACLE else 0)

        def voisins(v):
            for dl, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                u = (v[0] + dl, v[1] + dc)
                if 0 <= u[0] < t.hauteur and 0 <= u[1] < t.largeur:
                    yield u

        dp = [{} for _ in range(1 << k)]
        origine = [{} for _ in range(1 << k)]
        for i, c in enumerate(clients):
            dp[1 << i][c] = poids(c)
            origine[1 << i][c] = None
        for masque in range(1, 1 << k):
            d, o = dp[masque], origine[masque]
            sub = (masque - 1) & masque
            while sub:
                autre = masque ^ sub
                if sub < autre:
                    for v, cout in dp[sub].items():
                        if v in dp[autre]:
                            total = cout + dp[autre][v] - poids(v)
                            if total < d.get(v, INF):
                                d[v] = total
                                o[v] = ("fusion", sub)
                sub = (sub - 1) & masque
            a_traiter = set(d)
            while a_traiter:
                v = min(a_traiter, key=lambda case: d[case])
                a_traiter.remove(v)
                cout = d[v]
                for u in voisins(v):
                    nc = cout + poids(u)
                    if nc < d.get(u, INF):
                        d[u] = nc
                        o[u] = ("chemin", v)
                        a_traiter.add(u)
        complet = (1 << k) - 1
        if entree not in dp[complet]:
            return -1, {}, []
            
        cases = set()
        arcs_coords = set()
        pile = [(complet, entree)]
        while pile:
            masque, v = pile.pop()
            cases.add(v)
            o = origine[masque][v]
            if o is None:
                continue
            if o[0] == "fusion":
                pile.append((o[1], v))
                pile.append((masque ^ o[1], v))
            else:
                p = o[1]
                arcs_coords.add((v, p))
                pile.append((masque, p))

        ids = {entree: 0}
        for c in sorted(cases):
            if c not in ids:
                ids[c] = len(ids)

        noeuds = {n: coords for coords, n in ids.items()}
        arcs = sorted({tuple(sorted((ids[a], ids[b]))) for a, b in arcs_coords})
        return 0, noeuds, arcs


class StrategieReseauAuto(StrategieReseau):
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        entree = t.get_entree()
        if entree is None:
            return -1, {}, []
        ids = {entree: 0}          
        arcs = []
        for client in t.get_clients():
            chemin = self.plus_court_chemin(t, entree, client)
            for prec, cour in zip(chemin, chemin[1:]):
                if cour not in ids:
                    ids[cour] = len(ids)
                arc = tuple(sorted((ids[prec], ids[cour])))
                if arc not in arcs:
                    arcs.append(arc)

        noeuds = {n: coords for coords, n in ids.items()}
        return 0, noeuds, arcs

    def plus_court_chemin(self, t: Terrain, depart: tuple[int, int], arrivee: tuple[int, int]) -> list[tuple[int, int]]:
        parents = {depart: None}
        file = deque([depart])
        while file:
            l, c = file.popleft()
            if (l, c) == arrivee:
                break
            for dl, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                v = (l + dl, c + dc)
                if (0 <= v[0] < t.hauteur and 0 <= v[1] < t.largeur
                        and v not in parents and t[v[0]][v[1]] != Case.OBSTACLE):
                    parents[v] = (l, c)
                    file.append(v)

        if arrivee not in parents:
            return []
        chemin = []
        p = arrivee
        while p is not None:
            chemin.append(p)
            p = parents[p]
        return chemin[::-1]