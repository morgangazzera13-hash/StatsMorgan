# StatsMorgan

Application web de statistiques de volley, installée sur iPhone et iPad depuis GitHub Pages. Interface en français, style « Papier » : clair, sobre, noir sur blanc.

## Fichiers

- `index.html` : toute l'application (HTML, CSS et JavaScript). Pas de framework ni d'étape de compilation.
- `sw.js` : fonctionnement hors ligne. `C` est le cache de l'application, `K` celui du moteur vidéo.
- `ballon-2.js` et `ballon-2.onnx` : détection du ballon (VballNet, licence MIT).
- `joueurs.onnx`, `posture.onnx`, `posture-2.onnx` : détection des joueurs et des postures. `posture-2.onnx` lit les bras quand la première note hésite, et le corps entier pour « Voir par étapes ».
- `numero.onnx` : numéro de maillot (0 à 99), lu pendant le suivi et utilisé seulement si la marge du suivi est sous 4,9.
- `filet-1.json` : petit réseau qui propose les blocks et attaques oubliés, d'après le corps, la place au filet et le ballon.
- `moteur.js`, `moteur-aide.js`, `moteur.wasm` : ONNX Runtime. Ne pas modifier.
- `LISEZ-MOI.txt` : notes de la version en cours.
- `outils/` : vérifications, non utilisées par l'application.
- `SUIVI.md` : carnet de bord partagé entre les discussions. Le lire au début de chaque travail et le mettre à jour à la fin, avec le reste des changements.

## Données

- Matchs : `localStorage`, clé `vb10`. Vidéos et données lourdes : IndexedDB.
- Ne jamais renommer ces clés ni changer leur format sans reprendre les anciennes données : les matchs déjà saisis seraient perdus.
- Les anciens liens (`#m=`) et les anciennes sauvegardes doivent toujours s'ouvrir.
- `G` (gestes) et `RS` (résultats) sont enregistrés par leur position dans les liens. Ajouter à la fin, ne jamais réordonner.

## Règles

- La vidéo ne quitte jamais le téléphone. N'ajouter aucun envoi vers un serveur.
- Tout texte saisi ou reçu passe par `esc()` avant d'aller dans `innerHTML`, et toute action importée par `cleanAct()`.
- L'application doit marcher hors ligne : pas de bibliothèque chargée depuis Internet.
- Penser au doigt et au gymnase : grands boutons, bon contraste, réseau lent.
- Modifier seulement ce qui est demandé, sans réécrire `index.html` en entier.

## Vérifier

- `node outils/verifier.mjs` : syntaxe, numéros de version, fichiers manquants. Rien à installer.
- `npm install`, puis `npx playwright install chromium` la première fois, puis `npm test` : saisie, liens et sauvegarde dans un navigateur.
- Ces tests ne couvrent ni l'analyse vidéo ni Safari. Toujours essayer sur l'iPhone.

## Publier

La branche `main` est la version en ligne. Suivre le skill `publier-statsmorgan`. Ne jamais pousser sur `main` sans l'accord de Morgan.
