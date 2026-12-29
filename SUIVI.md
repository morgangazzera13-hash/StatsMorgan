# Carnet de bord

Mémoire commune des discussions qui travaillent sur StatsMorgan. À lire au début, à mettre à jour à la fin.
Le dépôt est public : ni clé, ni nom de coéquipier, ni vidéo, ni sauvegarde. Rester court et remplacer ce qui n'est plus vrai. Le détail des versions est dans `LISEZ-MOI.txt`.

## Où on en est (29/12/2026)

- En préparation : version 48, bouton « Voir par étapes » sur une attaque, et score des sets qui n'est plus effacé en ouvrant la revue. Pas encore publiée, pas essayée sur iPhone.
- En ligne : version 47 (jeu au filet : blocks et attaques oubliés, à confirmer sur un match de Morgan).
- Version 46 (numéro de maillot lu quand un coéquipier ressemble au joueur suivi, choix gris ou couleur d'après le jaune en mouvement).
- Version 42 : match YouTube, noté à la main. Le lecteur s'ouvre et répond, mais la lecture n'a pas été confirmée sur iPhone.

## À faire

- [ ] Confirmer le jeu au filet sur un nouveau match de Morgan, avec toutes les actions notées, même les oubliées.
- [ ] Block nommé « Attaque » ou « Relais » : sur un match amateur, 0 block bien nommé sur les 5 retrouvés.
- [ ] Analyser les vidéos ajoutées par Morgan dans son projet Claude « App de volley » : vérifier l'angle, puis donner le score par geste et les erreurs fréquentes avant de modifier l'app.
- [ ] Regarder si l'app prend des lumières immobiles du gymnase pour le ballon.
- [ ] Essayer le mode YouTube sur iPhone : lecture dans la page, boutons, retour à une action.

## Ce qu'on a appris

- Jusqu'à la v47, ouvrir la revue des échanges effaçait le score de tous les sets, même sans rien toucher, et une action ajoutée ensuite était notée à 0–0. Corrigé en v48 : la suite du score est mise de côté pendant la revue (`rv.T`), puis remise à la fermeture.
- Voir par étapes : sur 10 attaques en 720p, 7 ont un saut découpé, 6 mesurées ; la 7e a un retour au sol vu trop tard et l'app le dit. Les 3 autres sont sans saut net. En 360p, le squelette n'est pas assez sûr : images montrées sans mesure. À 30 images par seconde, la hauteur est juste à 5 cm près environ.
- Une touche proposée peut être celle d'un coéquipier 2 à 3 s avant la vraie. Si elle est validée en corrigeant le geste, le score de fiabilité est faux.
- Jeu au filet (v47) : petit réseau sur 10 lectures du corps par seconde près du filet, appris sur 148 extraits triés d'un match pro et sur les vidéos de Morgan. Chaque vidéo jugée sans avoir servi à apprendre : 64 bons gestes sur 108 au lieu de 58, 20 fausses dans les deux cas. Sur un match amateur jamais vu : 10 sur 21 au lieu de 8, 4 fausses au lieu de 3. Peu d'actions, gain à confirmer.
- Une liste faite en validant seulement les propositions de l'app cache les oublis : le même essai donnait « aucun gain » avant de la compléter.
- Agrandir la vidéo par IA (trois modèles essayés) n'aide pas : le numéro est moins bien lu. Filmer plus net aide : 37 touches retrouvées sur 40, contre 32 avec la même vidéo abîmée.
- Safari sur iPhone calcule environ 50 fois plus lentement sur une page `http` du réseau local. Mesurer la vitesse en `https`.
- Numéro de maillot : essai sur 20 joueurs suivis tour à tour (4 sets, 2 salles, 3 photos chacun), jugé aux numéros lus à l'œil, avec un lecteur qui n'a jamais vu la salle : bon joueur 60 % sans le numéro, 83 % avec. Morgan au CCV est déjà bien suivi sans : aucun changement pour lui. Les touches retrouvées ne bougent pas (79 sur 98).
- Japon – France, set 1, jamais vu par le lecteur : le n°12 est bien suivi sur 64 images sur 70 où son numéro est lisible, contre 50 sans le numéro. Avec la même lecture du ballon en couleur, 8 de ses touches sur 20 sont retrouvées au lieu de 3.
- Pour choisir entre gris et couleur, la durée des vols ne suffit pas : elle est égale sur Japon – France, où la couleur est pourtant meilleure. En ne comptant que les vols sur du jaune en mouvement, le rapport couleur / gris après cinq échanges va de 1,09 à 1,23 quand il faut la couleur, et de 0,78 à 1,05 quand il faut le gris (11 essais, 4 matchs et un entraînement). Seuil : 1,07.
- En attaque, le joueur suivi est souvent perdu pendant la course et le saut. Relier les cadres avant et après n'a retrouvé aucune touche de plus.
- Traiter tout autre numéro lu comme une preuve contraire écarte plus de coéquipiers mais fait perdre le joueur trop souvent. Il faut comparer aux seuls numéros présents dans l'équipe.
- Ajouter des milliers de maillots étiquetés automatiquement n'améliore pas la lecture dans une salle nouvelle.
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
