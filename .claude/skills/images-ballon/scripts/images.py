#!/usr/bin/env python3
"""Extrait toutes les images d'un passage vidéo, nommées par leur temps exact. Rien ne sort de la machine."""
import argparse, re, subprocess, sys
from pathlib import Path

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("video")
p.add_argument("--debut", type=float, default=0, help="début en secondes")
p.add_argument("--duree", type=float, default=1, help="durée en secondes (défaut 1)")
p.add_argument("--fps", type=float, help="images par seconde (défaut : toutes celles de la vidéo)")
p.add_argument("--zone", help="partie de l'image à garder, en pixels : largeur:hauteur:x:y")
p.add_argument("--largeur", type=int, help="largeur maximale (défaut : taille d'origine)")
p.add_argument("--planche", help="regroupe aussi les images en grilles, par exemple 3x2")
p.add_argument("--max", type=int, default=300, help="nombre maximal d'images (défaut 300)")
p.add_argument("--sortie", required=True, help="dossier vide ou à créer")
a = p.parse_args()

video, out = Path(a.video).resolve(), Path(a.sortie)
if not video.is_file():
    sys.exit(f"Vidéo introuvable : {video}")
if a.debut < 0 or a.duree <= 0 or a.max < 1 or (a.fps is not None and a.fps <= 0) or (a.largeur is not None and a.largeur < 2):
    sys.exit("Début, durée, fps, largeur ou max incorrect.")
if a.zone and not re.fullmatch(r"\d+:\d+:\d+:\d+", a.zone):
    sys.exit("--zone attend largeur:hauteur:x:y")
if a.planche and not re.fullmatch(r"[1-9]\d?x[1-9]\d?", a.planche):
    sys.exit("--planche attend colonnesxlignes, par exemple 3x2")
if out.exists() and any(out.iterdir()):
    sys.exit(f"Le dossier n'est pas vide : {out}")
out.mkdir(parents=True, exist_ok=True)


def ffmpeg(*args):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", *args], capture_output=True, text=True, errors="replace")
    if r.returncode:
        sys.exit("ffmpeg a échoué :\n" + r.stderr[-1500:])
    return r.stderr


f = []
if a.fps:  # première vraie image de chaque intervalle, sans en inventer
    f.append(f"select='isnan(prev_selected_t)+gt(floor(t*{a.fps}+0.001),floor(prev_selected_t*{a.fps}+0.001))'")
if a.zone:
    f.append(f"crop={a.zone}")
if a.largeur:
    f.append(f"scale='min({a.largeur},iw)':-2")
f.append("showinfo")
log = ffmpeg("-ss", str(a.debut), "-t", str(a.duree), "-i", str(video), "-an", "-vf", ",".join(f),
             "-fps_mode", "passthrough", "-frames:v", str(a.max + 1), "-q:v", "2", str(out / "brut_%05d.jpg"))
temps = [float(t) for t in re.findall(r"\] n: *\d+ pts: *\S+ pts_time:(\S+)", log)]
brut = sorted(out.glob("brut_*.jpg"))
if not brut:
    sys.exit("Aucune image dans ce passage.")
if len(temps) < len(brut):
    sys.exit("Temps des images illisibles.")
coupe = len(brut) > a.max
for x in brut[a.max:]:
    x.unlink()
brut = brut[:a.max]

if a.planche:
    c, l = map(int, a.planche.split("x"))
    ffmpeg("-i", str(out / "brut_%05d.jpg"), "-frames:v", str(-(-len(brut) // (c * l))),
           "-vf", f"tile={c}x{l}:padding=6:color=white", "-q:v", "2", str(out / "planche_%03d.jpg"))
    for i, pl in enumerate(sorted(out.glob("planche_*.jpg"))):
        ts = temps[i * c * l:min((i + 1) * c * l, len(brut))]
        print(f"{pl} : " + " ".join(f"{a.debut + t:.3f}" for t in ts))
for x, t in zip(brut, temps):
    x.rename(out / f"t{a.debut + t:09.3f}.jpg")
print(f"{len(brut)} images de {a.debut + temps[0]:.3f} s à {a.debut + temps[len(brut) - 1]:.3f} s dans {out}")
if coupe:
    print(f"ATTENTION : arrêt à {a.max} images, le passage n'est pas complet (voir --max).")
