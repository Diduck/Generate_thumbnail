# Système de Génération de Miniatures 9:16

## Objectif
Générer des miniatures automatisées pour réseaux sociaux à partir d'un fichier texte contenant des titres.

## Règles de Design
- **Format** : 1080x1920 (Vertical 9:16).
- **Cycle de fond (toutes les 4 images)** : 
  1. Couleur 1 (Hex défini dans script)
  2. Couleur 2 (Hex défini dans script)
  3. Couleur 3 (Hex défini dans script)
  4. Photo aléatoire (80% d'opacité sur fond noir).
- **Texte** : Blanc, centré verticalement et horizontalement.
- **Police** : Chemin spécifié dans la config du script.

## Structure des Dossiers
- `./IMG/` : Contient les images JPG/PNG pour les fonds.
- `./fonts/` : Contient le fichier .ttf de la police.
- `./TITLES/<ma_liste_de_titre>.txt` : Liste des titres (1 par ligne).
- `generate_thumbnails.py` : Script Python de traitement.

## Commande pour Claude
"Lis le fichier `./TITLES/<ma_liste_de_titre>.txt` et lance le script Python pour générer les visuels."