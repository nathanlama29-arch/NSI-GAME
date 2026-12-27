# NSI-GAME
Jeu d’exploration sous-marine en 2D développé en Python avec Pyxel. Une jeune femme vous demande de retrouver son frère, disparu lors d’une plongée. Explorez les profondeurs en évitant les mines et les poissons pour préserver vos points de vie. (état actuel, à paufiner avec le choix de salles et la génération aléatoire)

## Lancer le jeu

Avec Python 3 installé, ouvrez un terminal à la racine du projet, dans le dossier qui contient `main.py`. Le jeu y cherche ses ressources et sa police de caractères.

Installez Pyxel une première fois avec la commande suivante.

```sh
python -m pip install pyxel
```

Pour démarrer le jeu, exécutez cette commande.

```sh
python main.py
```

Si votre système utilise la commande `python3`, remplacez `python` par `python3` dans les deux commandes.

### Dépannage dans VS Code

Si le bouton ▶ affiche `ModuleNotFoundError: No module named 'pyxel'`, regarde le chemin de `python.exe` dans la commande affichée dans le terminal. Chaque environnement Python a ses propres bibliothèques. Par exemple, si Pyxel est installé dans `.venv` et que VS Code lance Python 3.15, ce dernier ne peut pas importer Pyxel.

Pour garder l’interpréteur utilisé par le bouton ▶, copie son chemin depuis le terminal et utilise-le pour installer Pyxel. Par exemple, dans PowerShell pour une installation de Python 3.15 dans le dossier utilisateur :

```powershell
& "$env:LOCALAPPDATA\Programs\Python\Python315\python.exe" -m pip install pyxel
```

Une fois l’installation terminée, relance `main.py` avec le bouton ▶. L’avertissement éventuel concernant `pyxel.exe` et le `PATH` concerne la commande `pyxel` dans le terminal. L’import dans `main.py` fonctionne sans modification du `PATH`.

Si tu préfères utiliser le `.venv` du projet, ouvre la palette de commandes de VS Code (`Ctrl+Maj+P`), choisis **Python: Select Interpreter**, puis sélectionne `.venv\Scripts\python.exe`.

## Commandes

| Touche | Action |
| --- | --- |
| Entrée | Commencer la partie depuis le menu |
| Espace | Afficher immédiatement la suite du texte, puis passer à la réplique suivante au prochain appui |
| Z, Q, S, D ou flèches directionnelles | Se déplacer |
| Échap | Quitter le jeu |

## Organisation du code

- **`main.py`** est le point d’entrée. La classe `Game` gère le menu, les dialogues, la partie, la caméra et les collisions. À chaque image, `update()` met à jour le jeu et `draw()` l’affiche. Les classes `DialogBox`, `Player`, `Mine` et `Fish` sont définies dans ce même fichier.
- **`interface.py`** contient un prototype d’interface avec les classes `Jeu` et `Interface`.
- **`objet.py`** définit les classes `C4` et `grenade`.

La version actuelle de `main.py` fonctionne indépendamment de `interface.py` et de `objet.py`.

## Ressources

- `res.pyxres` contient les ressources Pyxel du jeu, dont la carte et les sprites.
- `res.pyxpal` définit la palette de couleurs.
- `4x6.bdf` fournit la police des dialogues.
- `assets/sprites/` regroupe les fichiers graphiques des sprites.
