---
name: images-ballon
description: À utiliser pour regarder un court passage vidéo image par image (30 par seconde ou plus, pleine résolution), par exemple suivre le ballon, voir un contact ou vérifier l'analyse de StatsMorgan. Pour résumer une vidéo entière, préférer Watch.
---

# Images du ballon

Le script `scripts/images.py`, à côté de ce fichier, demande seulement Python et `ffmpeg`. Il garde les vraies images de la vidéo, à leur temps exact, et n'envoie rien sur Internet. Les images que Claude ouvre sont, elles, lues dans la conversation : le dire si la vidéo est sensible.

## Méthode

1. Repérer le passage. S'il est inconnu, parcourir la vidéo avec `--fps 1 --duree 60 --largeur 640 --planche 4x3`.
2. Extraire 1 à 2 secondes, toutes les images, en planches :

```bash
python3 <dossier du skill>/scripts/images.py match.mp4 --debut 12.4 --duree 1 --largeur 960 --planche 3x2 --sortie <dossier vide>
```

3. Lire les planches dans l'ordre. Les temps affichés suivent les cases, de gauche à droite puis de haut en bas.
4. Si le ballon est trop petit, garder la pleine résolution autour de lui avec `--zone largeur:hauteur:x:y`, ou ouvrir l'image seule `t00012.433.jpg`.

Sans `--fps`, toutes les images sortent : 30 par seconde pour une vidéo à 30, 60 pour une vidéo à 60. Demander plus que la vidéo n'en contient n'en crée pas.

## Limites

- 1 seconde à 30 images coûte beaucoup de lecture : rester sur des passages courts, pas un match entier.
- Ne pas inventer la position du ballon s'il est flou ou caché : dire sur quelles images il n'est pas visible.
- Ne jamais ajouter les images ou la vidéo au dépôt.
