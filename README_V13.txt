STATSMORGAN — VERSION 13

Contenu
- index.html : application corrigée
- sw.js : cache de l'application mis à jour en v13
- manifest.webmanifest et icônes : conservés depuis l'archive d'origine

Améliorations apportées
1. Vidéo d'un match enregistrée localement dans IndexedDB, puis rechargée lorsque tu sélectionnes à nouveau ce match sur le même appareil/navigateur.
2. Export et import d'une sauvegarde JSON des matchs, actions, scores et coupes.
3. Réinitialisation du contexte de saisie lors du changement ou de la création d'un match, pour éviter de reprendre le score ou le geste du match précédent.
4. Suppression du terme familier « Chier » dans l'interface, remplacé par « Erreur directe » (les données historiques restent compatibles).
5. Protection de l'affichage des noms de match importés ou saisis.

À savoir
- Les vidéos restent stockées sur l'appareil où elles ont été importées. Elles ne sont pas incluses dans la sauvegarde JSON et ne sont pas synchronisées entre appareils.
- iOS peut refuser le stockage d'une très grosse vidéo si l'espace ou le quota disponible est insuffisant. Dans ce cas, l'application affiche un avertissement et la vidéo reste disponible pour la session en cours.
- Avant une mise à jour, exporte une sauvegarde JSON depuis l'onglet Données.

Publication GitHub Pages
1. Décompresse l'archive.
2. Dans le dépôt GitHub StatsMorgan, remplace les fichiers existants par ceux de cette archive.
3. Valide (commit) les modifications sur la branche publiée par GitHub Pages.
4. Recharge l'application. Si l'ancienne version reste affichée sur l'iPhone, ferme complètement l'application web puis rouvre-la. Le cache du service worker a été versionné en v13.

Validation technique effectuée
- Syntaxe JavaScript vérifiée avec Node.js.
- Fichiers d'origine et icônes conservés.
