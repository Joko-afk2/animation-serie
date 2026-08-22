"""Animation pédagogique : sommes partielles et convergence d'une série.

Rendu (qualité basse, ouvre la vidéo) :
    manim -pql series_sommes_partielles.py SommesPartielles

Qualité haute (1080p) :
    manim -pqh series_sommes_partielles.py SommesPartielles
"""

from manim import *

COULEUR_TERME = BLUE
COULEUR_SOMME = GOLD
COULEUR_LIMITE = GREEN


class SommesPartielles(Scene):
    def construct(self):
        self.partie_titre()
        self.partie_suite()
        self.partie_serie()
        self.partie_sommes()
        self.partie_axe()
        self.partie_definition()
        self.partie_pourquoi()

    def fade_all(self):
        if self.mobjects:
            self.play(*[FadeOut(m) for m in self.mobjects])

    def partie_titre(self):
        titre = Text("Les séries", font_size=72, weight=BOLD)
        sous = Text(
            "Sommes partielles et convergence",
            font_size=36,
            color="#C8C8C8",
        )
        sous.next_to(titre, DOWN, buff=0.45)
        self.play(Write(titre))
        self.play(FadeIn(sous, shift=UP * 0.2))
        self.wait(1.6)
        self.fade_all()

    def partie_suite(self):
        rubrique = Text("1.  La suite", font_size=36, color=YELLOW)
        rubrique.to_edge(UP)

        suite = MathTex(r"u_n = \dfrac{1}{2^n}", font_size=72)
        self.play(FadeIn(rubrique))
        self.play(Write(suite))
        self.wait(0.8)

        termes = MathTex(
            r"u_0 = 1,\quad "
            r"u_1 = \dfrac{1}{2},\quad "
            r"u_2 = \dfrac{1}{4},\quad "
            r"u_3 = \dfrac{1}{8},\quad \ldots",
            font_size=40,
        )
        termes.next_to(suite, DOWN, buff=0.9)
        self.play(suite.animate.shift(UP * 0.6))
        termes.next_to(suite, DOWN, buff=0.85)
        self.play(Write(termes))
        self.wait(1.8)
        self.fade_all()

    def partie_serie(self):
        rubrique = Text("2.  La série", font_size=36, color=YELLOW)
        rubrique.to_edge(UP)

        serie = MathTex(
            r"\sum_{n=0}^{+\infty} \dfrac{1}{2^n}",
            font_size=80,
        )
        question = Text(
            "Que signifie vraiment cette écriture ?",
            font_size=32,
            color="#C8C8C8",
        )
        question.next_to(serie, DOWN, buff=0.8)

        self.play(FadeIn(rubrique))
        self.play(Write(serie))
        self.play(FadeIn(question, shift=UP * 0.2))
        self.wait(1.8)
        self.fade_all()

    def partie_sommes(self):
        rubrique = Text("Les sommes partielles", font_size=36, color=YELLOW)
        rubrique.to_edge(UP)
        self.play(FadeIn(rubrique))

        s0 = MathTex(r"S_0 = 1", font_size=52)
        s1 = MathTex(r"S_1 = 1 + \dfrac{1}{2}", font_size=52)
        s2 = MathTex(r"S_2 = 1 + \dfrac{1}{2} + \dfrac{1}{4}", font_size=52)
        etc = MathTex(r"\ldots", font_size=52)

        colonnes = VGroup(s0, s1, s2, etc).arrange(DOWN, aligned_edge=LEFT, buff=0.38)
        colonnes.move_to(ORIGIN).shift(UP * 0.15)

        for formule in (s0, s1, s2, etc):
            self.play(Write(formule), run_time=0.9)
            self.wait(0.25)

        self.wait(0.6)

        general = MathTex(
            r"S_N = \sum_{n=0}^{N} u_n",
            font_size=56,
            color=COULEUR_SOMME,
        )
        nom = Text(
            "somme partielle d'ordre  N",
            font_size=30,
            color="#C8C8C8",
        )
        bas = VGroup(general, nom).arrange(DOWN, buff=0.28)
        bas.to_edge(DOWN, buff=0.45)

        cadre = SurroundingRectangle(general, color=COULEUR_SOMME, buff=0.18)
        self.play(Write(general), Create(cadre), FadeIn(nom))
        self.wait(2.2)
        self.fade_all()

    def partie_axe(self):
        rubrique = Text(
            "Les sommes partielles s'approchent d'une limite",
            font_size=32,
            color=YELLOW,
        )
        rubrique.to_edge(UP)
        self.play(FadeIn(rubrique))

        axe = NumberLine(
            x_range=[0, 2.3, 0.5],
            length=11.2,
            include_numbers=True,
            decimal_number_config={"num_decimal_places": 1},
            font_size=28,
        )
        axe.shift(DOWN * 0.15)
        self.play(Create(axe))

        ligne_limite = DashedLine(
            axe.n2p(2) + UP * 0.85,
            axe.n2p(2) + DOWN * 0.55,
            color=COULEUR_LIMITE,
            dash_length=0.12,
        )
        label_limite = MathTex(r"2", font_size=40, color=COULEUR_LIMITE)
        label_limite.next_to(ligne_limite, UP, buff=0.12)
        self.play(Create(ligne_limite), FadeIn(label_limite))

        couleurs = [BLUE_B, BLUE_C, TEAL, GOLD, ORANGE]
        formule_sn = MathTex(r"S_0 = 1", font_size=44, color=COULEUR_SOMME)
        formule_sn.to_edge(DOWN, buff=0.5)
        self.play(Write(formule_sn))

        gauche = 0.0
        for n in range(5):
            longueur = 2 ** (-n)
            droite = gauche + longueur
            barre = Line(
                axe.n2p(gauche) + UP * 0.28,
                axe.n2p(droite) + UP * 0.28,
                color=couleurs[n],
                stroke_width=14,
            )
            animations = [GrowFromEdge(barre, LEFT)]
            if n <= 2:
                etiq = MathTex(rf"\tfrac{{1}}{{{2**n}}}" if n else r"1", font_size=28)
                etiq.set_color(couleurs[n])
                etiq.next_to(barre, UP, buff=0.12)
                animations.append(FadeIn(etiq))

            self.play(*animations, run_time=0.7)

            nouvelle = MathTex(
                rf"S_{n} = {self._fraction_sn(n)}",
                font_size=44,
                color=COULEUR_SOMME,
            )
            nouvelle.to_edge(DOWN, buff=0.5)
            self.play(Transform(formule_sn, nouvelle), run_time=0.55)
            gauche = droite

        self.wait(0.8)
        conclusion = MathTex(
            r"S_N = 2 - \dfrac{1}{2^N} \longrightarrow 2",
            font_size=48,
            color=COULEUR_LIMITE,
        )
        conclusion.next_to(rubrique, DOWN, buff=0.35)
        self.play(Write(conclusion))
        self.wait(2.2)
        self.fade_all()

    def _fraction_sn(self, n: int) -> str:
        numerateur = 2 ** (n + 1) - 1
        denominateur = 2**n
        if n == 0:
            return "1"
        return rf"\dfrac{{{numerateur}}}{{{denominateur}}}"

    def partie_definition(self):
        rubrique = Text(
            "3.  Définition de la convergence",
            font_size=34,
            color=YELLOW,
        )
        rubrique.to_edge(UP)
        self.play(FadeIn(rubrique))

        phrase = Tex(
            r"La série $\sum u_n$ est convergente si la suite des sommes partielles\\[6pt]",
            r"converge vers une limite finie.",
            font_size=36,
        )
        phrase.shift(UP * 1.35)
        self.play(FadeIn(phrase, shift=UP * 0.15))
        self.wait(1.2)

        equiv = MathTex(
            r"\sum u_n \text{ converge }",
            r"\iff",
            r"(S_N)_{N}",
            r"\text{ converge}",
            font_size=44,
        )
        equiv[2].set_color(COULEUR_SOMME)
        self.play(Write(equiv))
        self.wait(1.4)

        implication = MathTex(
            r"S_N \longrightarrow S",
            r"\quad\Longrightarrow\quad",
            r"\sum_{n=0}^{+\infty} u_n = S",
            font_size=44,
        )
        implication.next_to(equiv, DOWN, buff=0.85)
        implication[0].set_color(COULEUR_SOMME)
        implication[2].set_color(COULEUR_LIMITE)
        self.play(Write(implication))

        fonda = Text("C'est la définition fondamentale.", font_size=30, color="#C8C8C8")
        fonda.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(fonda))
        self.wait(2.4)
        self.fade_all()

    def partie_pourquoi(self):
        rubrique = Text(
            "4.  Pourquoi cette définition est importante",
            font_size=32,
            color=YELLOW,
        )
        rubrique.to_edge(UP)
        self.play(FadeIn(rubrique))

        idee = Text(
            "Une série n'est pas « une addition bizarre avec des points de suspension ».",
            font_size=28,
        )
        idee.next_to(rubrique, DOWN, buff=0.55)
        self.play(FadeIn(idee))
        self.wait(1.0)

        naive = MathTex(
            r"1 + \dfrac{1}{2} + \dfrac{1}{4} + \dfrac{1}{8} + \cdots",
            font_size=48,
        )
        naive.shift(UP * 0.15)
        self.play(Write(naive))
        self.wait(0.8)

        fleche = MathTex(r"\text{signifie réellement}", font_size=34, color="#C8C8C8")
        fleche.next_to(naive, DOWN, buff=0.45)
        self.play(FadeIn(fleche))

        vrai = MathTex(
            r"\lim_{N \to +\infty}",
            r"\left(1 + \dfrac{1}{2} + \dfrac{1}{4} + \cdots + \dfrac{1}{2^N}\right)",
            font_size=44,
        )
        vrai.next_to(fleche, DOWN, buff=0.45)
        vrai[0].set_color(COULEUR_LIMITE)
        cadre = SurroundingRectangle(vrai, color=COULEUR_LIMITE, buff=0.22)
        self.play(Write(vrai), Create(cadre))
        self.wait(2.6)

        fin = Text("La série, c'est la limite des sommes partielles.", font_size=32)
        fin.to_edge(DOWN, buff=0.45)
        self.play(FadeIn(fin, shift=UP * 0.15))
        self.wait(2.5)
        self.fade_all()

        outro = Text("Merci", font_size=56)
        self.play(Write(outro))
        self.wait(1.4)
