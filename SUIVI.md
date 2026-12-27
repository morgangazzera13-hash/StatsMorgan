# Carnet de bord

Mémoire commune des discussions qui travaillent sur StatsMorgan. À lire au début, à mettre à jour à la fin.
Le dépôt est public : ni clé, ni nom de coéquipier, ni vidéo, ni sauvegarde. Rester court et remplacer ce qui n'est plus vrai. Le détail des versions est dans `LISEZ-MOI.txt`.

## Où on en est (27/12/2026)

- En ligne : version 45 (bras relus par un deuxième modèle quand l'app hésite).
- Version 42 : match YouTube, noté à la main. Le lecteur s'ouvre et répond, mais la lecture n'a pas été confirmée sur iPhone.

## À faire

- [ ] Analyser les vidéos ajoutées par Morgan dans son projet Claude « App de volley » : vérifier l'angle, puis donner le score par geste et les erreurs fréquentes avant de modifier l'app.
- [ ] Regarder si l'app prend des lumières immobiles du gymnase pour le ballon.
- [ ] Essayer le mode YouTube sur iPhone : lecture dans la page, boutons, retour à une action.

## Ce qu'on a appris

- Sur quatre matchs, 29 touches ratées suivies étape par étape : le contact ballon est trouvé dans 24 cas, et 17 fois c'est la note « mes mains sont sur le ballon » qui refuse. De dos, le modèle de posture laisse les bras le long du corps.
- Les versions plus lourdes du même modèle (BlazePose full et heavy) ne font pas mieux. RTMPose-s, ajouté à la première note, retrouve 95 touches sur 124 au lieu de 89 sans fausse de plus, chaque match étant jugé par un réglage fait sur les autres. Comparer avec les bras des voisins n'apporte rien.
- L'app lit le ballon sur une image grise. Un ballon jaune sur un parquet clair s'y voit mal : 18 à 20 % des images lues, contre environ 50 % dans la salle de Morgan. La v44 lit les cinq premiers échanges dans les deux versions et garde la meilleure. Sur un même match, deux sets : 15 touches retrouvées sur 27 en gris, 20 en couleur. Tout le gain vient du set qui a servi au réglage, l'autre reste à 11 sur 15.
- Relancer l'app sur la même vidéo ne donne pas exactement les mêmes actions, car le navigateur saute des images en accéléré. Un écart d'une ou deux actions ne prouve rien.
- L'app attend une caméra fixe, centrée derrière notre terrain, en hauteur. De côté, la distance au filet n'est presque jamais calculée.
- Essai du 26/12/2026, version 41, 20 échanges filmés de côté (VNL-STES, images de 398 × 224) : bon geste 36 fois sur 78 (46 %), ballon bien placé 32 sur 78, block 0 sur 10. Le joueur et le moment étaient donnés à l'app. Ce chiffre ne dit rien de sa précision sur les vidéos de Morgan.
- Dans cet essai, l'app a parfois pris un projecteur, le public ou une publicité pour le ballon.
- Une page web ne peut pas lire les images d'une vidéo YouTube : l'analyse automatique demande le fichier.
- Gemini se trompe sur l'angle de la caméra et n'est pas fiable pour compter les touches. Regarder les images soi-même.

## Pistes abandonnées

- VNL-STES : vue de côté, caméra mobile, licence des images non trouvée.
- VolliQ : caméras dans les coins, un seul match, aucun geste noté, 56 Go.
- Télécharger des matchs YouTube : pas sans l'accord du propriétaire.

## Matchs YouTube filmés de derrière (angle vérifié sur les images d'aperçu)

- Final Four Nationale 2, le meilleur pour commencer : https://www.youtube.com/watch?v=ntpG4KcYtxg
- États-Unis – Italie : https://www.youtube.com/watch?v=z_4Xzr520b0
- Universités et clubs japonais : https://www.youtube.com/watch?v=mwiB5raBdoc, https://www.youtube.com/watch?v=8ezEys70n5g, https://www.youtube.com/watch?v=lYwfR9xzqto
- Caméra basse, moins bien : https://www.youtube.com/watch?v=Z46tdtuHs20, https://www.youtube.com/watch?v=CZeihNdPeVo
