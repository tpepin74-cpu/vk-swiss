# VK Swiss — Maquette du site vitrine (refonte 2026)

Maquette HTML multipage du nouveau site vitrine de VK Swiss (plantes ayurvédiques et ghee suisse), réalisée par l'Agence Cerf à Lunettes, à reconstruire en WordPress + Elementor Pro (voir `GUIDE-WORDPRESS.md`).

- Pas de vente en ligne. Aucune allégation de santé (droit suisse OIDAl / UE 1924/2006) : voir `informations-reglementaires.html` et la checklist du guide.
- Storytelling 3D au scroll : séquences Runway (`assets/story`), photos de laboratoire (`assets/lab`), coffrets 3D Blender (`assets/3d`, script `blender/box.py`).
- Pages générées par `build/build.py` à partir de `build/data.py` (`python3 build/build.py`, `STAGING=0` pour retirer le noindex).
- Conseiller local et navigation mobile type application : `assets/js/app.js` + `assets/js/data.js`.
