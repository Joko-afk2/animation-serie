# Animation Manim — Sommes partielles et convergence

## Ce qu'il faut installer

Trois outils travaillent ensemble :

1. **Python** — déjà présent (3.13).
2. **Manim** — bibliothèque qui décrit l'animation en Python. Installé dans ce projet.
3. **FFmpeg** — assemble les images en vidéo. Installé via `winget`.
4. **LaTeX (MiKTeX)** — déjà présent chez toi. Manim s'en sert pour les formules (`MathTex`).

Si tu réinstalles plus tard sur une autre machine :

```powershell
python -m pip install manim
winget install --id Gyan.FFmpeg -e --accept-package-agreements --accept-source-agreements
```

Ferme puis rouvre le terminal après l'installation de FFmpeg, pour que le `PATH` soit à jour.

## Comment Manim fonctionne

Tu n'édites pas une timeline comme dans un logiciel de montage. Tu écris une **scène** : une classe Python qui hérite de `Scene`. Dans `construct`, chaque `self.play(...)` est une animation, chaque `self.wait(...)` une pause.

```python
from manim import *

class HelloManim(Scene):
    def construct(self):
        titre = Text("Bonjour Manim !")
        self.play(Write(titre))      # apparition
        self.wait(1)                # pause d'une seconde
```

La commande `manim` :

1. exécute `construct` ;
2. génère les formules avec LaTeX ;
3. dessine chaque image ;
4. assemble la vidéo avec FFmpeg.

Le fichier sort dans `media/videos/<nom_du_fichier>/<qualité>/`.

## Lancer les animations

Dans ce dossier, dans un **nouveau** terminal PowerShell :

```powershell
# Mini-exemple (rapide) — qualité basse, lecture automatique
manim -pql exemple_intro.py HelloManim

# Cours : sommes partielles + définition de la convergence
manim -pql series_sommes_partielles.py SommesPartielles

# Même vidéo en 1080p (plus long à calculer)
manim -pqh series_sommes_partielles.py SommesPartielles
```

La version 1080p rendue est aussi copiée dans `output/SommesPartielles_1080p.mp4`.
Le cache de rendu reste dans `media/videos/series_sommes_partielles/1080p60/`.

Options utiles :

| Option | Rôle |
|--------|------|
| `-p` | ouvre la vidéo à la fin |
| `-ql` | qualité basse (480p, rapide pour tester) |
| `-qh` | qualité haute (1080p) |
| `-qk` | 4K |

## Fichiers

- `exemple_intro.py` — première scène, pour voir le pipeline.
- `series_sommes_partielles.py` — animation du cours (suite \(u_n = 1/2^n\), sommes \(S_N\), définition de la convergence).
