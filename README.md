# Bulk File Renamer

Ajouter un préfixe à des lots de documents dans un dossier. La simulation est le comportement par défaut. Les extensions sont conservées et le filtre ignore la casse.

## Exemple reproductible

```sh
mkdir documents
touch documents/facture.pdf documents/annexe.PDF documents/notes.txt
python3 rename.py documents --prefix Lot-
python3 rename.py documents --prefix Lot- --apply
```

Résultat attendu avec `--apply` : `Lot-facture.pdf`, `Lot-annexe.PDF` et `notes.txt`. Une nouvelle exécution ignore les fichiers déjà préfixés. Utiliser `--ext jpg` pour cibler les photos.

Le programme ignore les sous-dossiers, les fichiers cachés commençant par un point et les liens symboliques. Il vérifie les collisions avant traitement. Chaque nouveau nom est créé par lien physique avant de retirer l’ancien. Cette opération exige un système de fichiers compatible. Une interruption peut laisser deux noms pour un fichier ou un lot partiellement traité. Utiliser un dossier stable et conserver une copie des documents importants.

## Prérequis et tests

Python 3.10 ou plus récent sur Linux ou macOS. Aucune bibliothèque Python externe à installer. Lancer les tests depuis la racine du projet.

```sh
python3 -m unittest -v
```
