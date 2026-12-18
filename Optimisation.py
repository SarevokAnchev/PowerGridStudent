"""Optimisation du coût : parcours pondéré et sélection du meilleur candidat."""
from heapq import heappush, heappop
from Terrain import Case


def optimiser(t, entree, candidats_directs=()):
    if entree in (None, (-1, -1)):
        return -1, {}, []
    candidats = [construire(t, entree, p, loin)
                 for p in (0, 1, 2, 4) for loin in (False, True)]
    candidats.extend(candidats_directs)

    def critere(c):
        _, noeuds, arcs = c
        obstacles = sum(t[i][j] == Case.OBSTACLE for i, j in noeuds.values())
        manque = len(set(t.get_clients()) - set(noeuds.values()))
        return manque, 3 * len(arcs) + 2 * len(noeuds) + 2 * obstacles

    return min(candidats, key=critere)


def construire(t, entree, penalite_obstacle, loin=False):
    if entree == (-1, -1):
        return -1, {}, []
    noeuds = {0: entree}
    ids = {entree: 0}
    arcs = []
    clients = set(t.get_clients())
    # Chaque étape rattache le client le moins coûteux au réseau existant.
    while clients - ids.keys():
        restants = clients - ids.keys()
        # Variante : relier d'abord le client le plus éloigné
        # de l'entrée, puis raccorder les autres à ce tronc.
        objectif = max(restants, key=lambda p: (
            abs(p[0]-entree[0])+abs(p[1]-entree[1]), p)) if loin else None
        distances = {pos: 0 for pos in ids}
        parents = {}
        file = []
        for pos in sorted(ids):
            heappush(file, (0, pos))
        cible = None
        while file:
            cout, pos = heappop(file)
            if cout != distances[pos]:
                continue
            if pos in restants and (objectif is None or pos == objectif):
                cible = pos
                break
            i, j = pos
            for voisin in ((i-1, j), (i+1, j), (i, j-1), (i, j+1)):
                x, y = voisin
                if not (0 <= x < len(t.cases) and 0 <= y < len(t.cases[x])):
                    continue
                if voisin in ids:
                    continue
                # Arc : 3 ; nœud : 2 ; pénalité variable sur obstacle.
                nouveau = cout + 3 + 2 + (penalite_obstacle if t[x][y] == Case.OBSTACLE else 0)
                if nouveau < distances.get(voisin, float("inf")):
                    distances[voisin] = nouveau
                    parents[voisin] = pos
                    heappush(file, (nouveau, voisin))
        if cible is None:
            # Si le terrain est irrégulier et inaccessible, retour incomplet.
            break
        chemin = [cible]
        while chemin[-1] not in ids:
            chemin.append(parents[chemin[-1]])
        chemin.reverse()
        for a, b in zip(chemin, chemin[1:]):
            n = len(noeuds)
            ids[b] = n
            noeuds[n] = b
            arcs.append((ids[a], n))
    return 0, noeuds, arcs