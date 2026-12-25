---
name: publier-statsmorgan
description: À utiliser pour préparer ou publier une nouvelle version de StatsMorgan, l'application de stats de volley sur GitHub Pages.
---

# Publier StatsMorgan

1. Lire `CLAUDE.md` et partir de la dernière version de `main`. Travailler sur une branche.
2. Augmenter le numéro de version de 1 aux deux endroits : `Version N` en bas de `index.html` et `stats-morgan-vN` dans `sw.js`.
3. Si un modèle `.onnx` ou un fichier `ballon-N.js` a changé, lui donner un nouveau nom (par exemple `ballon-3.onnx`) et mettre à jour toutes ses références, y compris dans `outils/verifier.mjs`. Ces fichiers restent en cache sur les téléphones : sous le même nom, l'ancien serait gardé. Vérifier que le nouveau nom correspond toujours au motif `HV` de `sw.js`.
   Si un fichier `moteur` change, augmenter plutôt le numéro du cache `K` dans `sw.js`.
4. Lancer `node outils/verifier.mjs`, puis `npm test` si Playwright est installé. Corriger tout échec avant de continuer.
5. Mettre à jour `LISEZ-MOI.txt` : numéro de version, changements, fichiers à envoyer.
6. Résumer les changements et demander l'accord de Morgan avant de publier.
7. Après accord, fusionner dans `main`. Sans accès au dépôt, donner un zip des seuls fichiers modifiés, à envoyer sur GitHub par Add file > Upload files.

Rappeler ensuite à Morgan d'exporter sa sauvegarde (Données > Sauvegarde), d'attendre deux minutes, de fermer et rouvrir l'application deux fois, puis de vérifier le numéro en bas de l'écran Données.

Ne jamais annoncer que l'analyse vidéo ou l'iPhone ont été testés si ce n'est pas le cas.
