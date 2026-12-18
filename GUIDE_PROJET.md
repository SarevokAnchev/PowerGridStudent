# PowerGrid - utilisation du projet

Le README d'origine décrit le TP. Cette version finalisée complète les fonctions
manquantes en conservant les contributions de la branche dev-kamel.

## Lancement sous WSL / Linux

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python PowerGrid.py terrains/t1.txt --mode auto --svg t1.svg
python PowerGrid.py terrains/t2.txt --mode auto --svg t2.svg
python PowerGrid.py terrains/demo.txt --mode manuel
python Comparaison.py
python -m unittest -v
python -m xmlrunner discover -s test -o test-reports/
```

Le mode manuel commence au noeud d'entrée (identifiant 0).
Choix 1 : ajouter une case (ligne, colonne à partir de 0).
Choix 2 : relier deux noeuds voisins (identifiants).
Choix 3 : terminer et vérifier le réseau.
Le mode par défaut exécute les deux configurations.

Pour le terrain demo.txt, on peut ajouter (0,1), (0,2), (1,0),
puis relier 0-1, 1-2, 0-3. Coût attendu : 8,5 M€.

## Jenkins

Après installation sur Ubuntu conformément au README, créer un Pipeline dont
la définition est « Pipeline script from SCM », Git, branche */master,
chemin Jenkinsfile et URL du dépôt du groupe. Utiliser une clé de déploiement
en lecture seule en cas d'accès SSH. Installer également le plugin GitHub pour utiliser githubPush().
Le Jenkinsfile crée un venv, vérifie la syntaxe, produit un rapport PyLint,
bloque les erreurs détectées et publie les rapports XML avec JUnit.
Le plugin GitHub déclenche Jenkins après un push si un webhook fonctionnel
est configuré. Dans GitHub, Settings > Webhooks > Add webhook, utiliser
l'URL HTTPS autorisée du serveur Jenkins suivie de /github-webhook/,
avec l'événement push. Le serveur doit être accessible par GitHub et
protégé ; ne pas exposer un Jenkins local non sécurisé. Si ce n'est pas
possible dans WSL, pollSCM vérifie les changements toutes les 15 minutes.
Le workflow GitHub Actions ci.yml lance aussi les contrôles à chaque push
ou pull request une fois Actions activé sur le fork.

Toute nouvelle modification doit être testée avant la fusion dans master.
