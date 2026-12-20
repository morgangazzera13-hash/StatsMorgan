STATSMORGAN V14 — NOTES DE VERSION

Objectif
Améliorer la segmentation des échanges afin de réduire les périodes hors-jeu dans le résumé vidéo.

Modifications
- Segmentation audio/visuelle repensée avec groupes d'impacts, détection des longues interruptions et seuil de mouvement.
- Conservation possible d'un échange à contact unique si l'activité visuelle est suffisamment nette.
- Marges avant/après action réduites et configurables via les paramètres existants.
- Timeline interactive des séquences retenues ; toucher une séquence permet de la relire.
- Affichage du nombre de séquences et du temps total conservé.
- Ajout d'une validation explicite du résumé et conservation de l'état de validation dans les données du match.
- Correction des textes d'aide et mise à jour du cache service worker.
- Conservation du nom de la base IndexedDB existante et du stockage local existant afin de préserver les vidéos et matchs de la v13.

Limite importante
Cette version est une détection assistée par les impacts audio et le mouvement global de l'image. Elle ne suit pas le ballon individuellement et ne reconnaît pas encore les sifflets de manière dédiée. Une caméra fixe montrant tout le terrain, un son clair et une validation humaine restent importants. Les pourcentages de confiance sont des indicateurs heuristiques, pas des probabilités calibrées.

Tests effectués
- Vérification syntaxique JavaScript avec Node.js : réussie.
- Test de segmentation synthétique : deux échanges séparés, rejet d'un bruit isolé sans mouvement et conservation d'un échange à contact unique avec activité visuelle : réussis.
- Vérification des identifiants HTML utilisés par le JavaScript : aucun identifiant manquant ni doublon détecté.

Non testé
- Pas de vidéo réelle de match fournie pour mesurer la précision.
- Pas de test complet sur iPhone/Safari ni de test de stockage réel IndexedDB sur appareil.
- Le site GitHub Pages n'a pas été publié depuis cette archive.

Publication
Décompresser l'archive et remplacer les fichiers du dépôt GitHub Pages par les fichiers fournis, à la racine du dépôt. Puis attendre la fin du déploiement GitHub Pages et recharger l'application. Garder une copie de sauvegarde du dépôt avant remplacement.
