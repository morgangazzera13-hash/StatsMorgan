---
name: installer-watch
description: À utiliser pour installer, réinstaller ou configurer le plugin Watch (claude-video) et sa clé Gemini, par exemple dans une nouvelle session cloud où il a disparu. Pas pour analyser une vidéo quand Watch est déjà prêt.
---

# Installer Watch

Répondre en français, simplement. Sauter les étapes déjà faites.

## 1. Installer le plugin

```bash
claude plugin list | grep -A3 'watch@claude-video' || {
  claude plugin marketplace add bradautomates/claude-video &&
  claude plugin install watch@claude-video
}
```

Signaler les permissions affichées à l'installation. Si `/watch:watch` n'apparaît pas ensuite, proposer `/reload-plugins`.

## 2. Vérifier les outils

```bash
for o in ffmpeg ffprobe yt-dlp; do command -v "$o" || echo "manquant : $o"; done
```

`yt-dlp` ne sert qu'aux vidéos en ligne. S'il manque et que l'utilisateur en a besoin : `uv tool install yt-dlp` (ou `pip install yt-dlp`). En session cloud, le réseau peut bloquer le site de la vidéo : le dire, ne pas contourner.

## 3. Configurer la clé Gemini

Vérifier si elle existe déjà, sans jamais l'afficher :

```bash
f=~/.config/watch/.env
if [ -n "$GEMINI_API_KEY" ] || grep -qE '^GEMINI_API_KEY=.+' "$f" 2>/dev/null; then echo "clé présente"; else echo "clé absente"; fi
```

Si elle est absente, dire qu'une clé se crée sur https://aistudio.google.com/apikey et que Watch marche aussi sans elle, avec le moteur local. Ne pas demander de la coller dans le chat : elle resterait dans l'historique. Sur son ordinateur, l'utilisateur peut la saisir lui-même dans son terminal :

```bash
(umask 077; mkdir -p ~/.config/watch; read -rsp 'Clé Gemini : ' k; printf 'GEMINI_API_KEY=%s\n' "$k" >> ~/.config/watch/.env; chmod 600 ~/.config/watch/.env)
```

S'il choisit quand même de donner la clé dans le chat, l'écrire dans ce fichier :

- garder les autres lignes du fichier et remplacer seulement `GEMINI_API_KEY=` ;
- droits `600` sur le fichier ;
- une clé ne contient pas d'espace : s'il y en a un, demander la clé exacte plutôt que deviner ;
- ne pas répéter la clé, ne jamais la mettre dans un dépôt, un commit ou ce skill.

## 4. Conclure

Dire ce qui est installé, ce qui manque et ce qui n'a pas été testé. Rappeler :

- avec une clé Gemini, la vidéo entière est envoyée à Google ; pour la garder sur la machine, lancer Watch avec le moteur local (`WATCH_ENGINE=local`) ;
- en session cloud, le plugin et la clé disparaissent avec le conteneur.
