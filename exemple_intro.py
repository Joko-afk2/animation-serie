"""Mini-exemple pour comprendre le pipeline Manim.

Rendu (qualité basse, ouvre la vidéo) :
    manim -pql exemple_intro.py HelloManim
"""

from manim import *


class HelloManim(Scene):
    def construct(self):
        titre = Text("Bonjour Manim !", font_size=56)
        self.play(Write(titre))
        self.wait(0.8)

        formule = MathTex(r"\sum_{n=0}^{+\infty} \frac{1}{2^n} = 2", font_size=56)
        formule.next_to(titre, DOWN, buff=0.7)
        self.play(FadeIn(formule, shift=UP * 0.3))
        self.play(Indicate(formule, color=YELLOW))
        self.wait(1.5)
