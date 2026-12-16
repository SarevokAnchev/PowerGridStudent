
from Terrain import Terrain, Case

class StrategieReseau:
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        return -1, {}, []

class StrategieReseauManuelle(StrategieReseau):
    # TODO afficher le terrain à l'utilisateur après chaque action
    # afficher() et afficher_avec_terrain() dans Reseau.py donc import possible

    # DONE permettre à l'utilisateur de communiquer un chiffre pour faire un choix
    def _saisir_entier(self, message: str, defaut: int | None = None) -> int | None:
        saisie = input(message).strip()
        if saisie == "" and defaut is not None:
            return defaut
        try:
            return int(saisie)
        except ValueError:
            print("Erreur : veuillez entrer un entier valide.")
            return None

    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        # DONE définir les différents choix possible
        # definir_entree()
        # ajouter_noeud() -> enlever_noeud() ?
        # ajouter_arc() -> enlever_arc() ?
        from Reseau import Reseau  # Import local pour éviter l'import circulaire

        reseau = Reseau()

        while True:
            print("\n--- Terrain et réseau actuel ---")
            reseau.afficher_avec_terrain(t)
            reseau.afficher()
            #On redonne le cout à chaque action
            print(f"Coût actuel : {reseau.calculer_cout(t)} M€")

            print("\nActions :")
            print("  1. Ajouter un nœud")
            print("  2. Ajouter un arc")
            print("  3. Définir le nœud d'entrée")
            print("  4. Supprimer un nœud / un arc")
            print("  0. Terminer")

            choix = input("Votre choix : ").strip()

            #Ajouter un nœud
            if choix == "1":
                id_suggere = max(reseau.noeuds.keys(), default=-1) + 1
                nid = self._saisir_entier(f"Clé du nœud (Entrée pour {id_suggere}) : ", defaut=id_suggere)
                if nid is None or nid < 0 or nid in reseau.noeuds:
                    print("Erreur : clé invalide ou déjà existante.")
                    continue

                ligne = self._saisir_entier(f"Ligne (0 à {t.hauteur - 1}) : ")
                colonne = self._saisir_entier(f"Colonne (0 à {t.largeur - 1}) : ")
                #Verifier que les données sont correctes
                if ligne is None or colonne is None:
                    continue
                if not (0 <= ligne < t.hauteur and 0 <= colonne < t.largeur):
                    print("Erreur : coordonnées hors du terrain.")
                    continue
                if (ligne, colonne) in reseau.noeuds.values():
                    print("Erreur : un nœud existe déjà sur cette case.")
                    continue

                reseau.ajouter_noeud(nid, (ligne, colonne))
                if t[ligne][colonne] == Case.ENTREE and reseau.noeud_entree == -1:
                    reseau.definir_entree(nid)

            #Ajouter un arc
            elif choix == "2":
                n1 = self._saisir_entier("Clé du premier nœud : ")
                n2 = self._saisir_entier("Clé du second nœud : ")
                #Toujours vérifier
                if n1 is None or n2 is None or n1 == n2:
                    print("Erreur : clés invalides.")
                    continue
                if n1 not in reseau.noeuds or n2 not in reseau.noeuds:
                    print("Erreur : l'un des nœuds n'existe pas.")
                    continue

                l1, c1 = reseau.noeuds[n1]
                l2, c2 = reseau.noeuds[n2]
                if abs(l1 - l2) + abs(c1 - c2) != 1:
                    print("Erreur : les nœuds doivent être sur des cases adjacentes.")
                    continue

                reseau.ajouter_arc(n1, n2)

            #Définir le nœud d'entrée
            elif choix == "3":
                return

            #Supprimer un nœud / un arc
            elif choix == "4":
                return

            #Terminer
            elif choix == "0":
                break
            else:
                print("Choix invalide.")

        # valider_reseau() à chaque étape ? 
        # valider_distribution() à la fin 
        # Que faire si échec de validation ? 
        # Tout recommencer ? 
        # Réponse : PowerGrid.py fait une vérif après StrategieReseauManuelle() et envoie un message d'erreur
        # Donc pas besoin de vérifier noeud et distribution ici


        return -1, {}, []

class StrategieReseauAuto(StrategieReseau):
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        # TODO
        return -1, {}, []

