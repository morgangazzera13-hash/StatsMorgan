# Mesures de la v39

Scripts qui ont servi à construire et à mesurer la v39 (voir « identite-v39 » dans les notes du projet). L'application ne les utilise pas.

- `version/` : étapes de construction de la v30 à la v39 (`patch30.py` à `patch39.py`, chacun repart du précédent) et essais de l'app (`t39*.py`).
- `ccv/` : suivi et actions sur CCV – Mongermont et « Entraînement test ».
- `graz/` : suivi (`geval.js`) et actions (`g5.py` puis `ev5.py`) sur les matchs pros.
- `identite/` : fabrication de `identite.onnx` (`emb2.py`, `lda.py`, `fin.py`).

Les chemins `/home/claude/...` sont ceux de l'espace de travail d'origine, à adapter.

Fichiers nécessaires mais absents d'ici : vidéos, sauvegardes, joueurs détectés, annotations de Graz (Volleyball Activity Dataset 2014, usage non commercial, https://www.tugraz.at/index.php?id=17751). Le dépôt est public : ne pas les y ajouter.
