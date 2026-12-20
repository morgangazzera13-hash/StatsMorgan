STATSMORGAN V16 — ANALYSE INDIVIDUELLE PAR JOUEUR

Base : StatsMorgan v15. Les fonctions existantes de saisie, analyse, vidéo, résumé, partage, export CSV et sauvegarde JSON sont conservées.

NOUVEAU
- Dans l'onglet Vidéo, créer une fiche joueur avec nom, numéro de maillot et poste.
- Sélectionner le joueur observé avant de saisir ses actions vidéo.
- Les nouvelles actions enregistrées avec la sélection active reçoivent le playerId de ce joueur.
- Rapport individuel : volume d'actions, résultats gagnants, erreurs, tableau des gestes et répartition par set.
- Les données joueurs sont enregistrées dans le match (localStorage existant).
- Les identifiants joueurs sont inclus dans le partage par lien et restaurés à l'import d'un lien récent ; les anciens liens restent compatibles.
- Les anciennes actions sans joueur restent non attribuées et ne sont pas artificiellement affectées au joueur sélectionné.

LIMITES
- Cette version ne fait pas de reconnaissance automatique du visage, du numéro de maillot ou du geste à partir des pixels vidéo. La sélection sert à attribuer au joueur les actions saisies/confirmées par l'utilisateur dans le flux vidéo.
- Les statistiques individuelles reflètent uniquement les actions explicitement attribuées à ce joueur. Les indicateurs ne sont pas inventés à partir d'une simple présence dans l'image.
- Aucune validation sur vidéo JA.MOV / CCV–Mongermont n'a été effectuée.

INSTALLATION
Remplacer index.html dans le dépôt GitHub Pages par celui de l'archive. Conserver le manifest, les icônes et le service worker existants ; incrémenter le nom de cache du service worker si le dépôt sert une ancienne version en cache.
