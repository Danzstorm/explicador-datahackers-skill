"""Escena propia de ManimGX: un flujo de 3 pasos que se dibuja en vertical (1080x1920).

Úsala como molde para diagramas animados (flujos, fórmulas, curvas) que luego entran
a la composición HTML como <video> sin audio. Cada clip cuenta una sola idea y no lleva frases largas dentro.

  manimgx inspect manim_pipeline_vertical.py
  manimgx render manim_pipeline_vertical.py   # ya sale 1080x1920 a 30 fps

Las fuentes se piden por nombre de familia instalada en el sistema (aquí Anton).
"""
import manimgx as m

# Lienzo vertical: con 1080x1920 el cuadro mide 8 unidades de ancho x ~14,2 de alto.
# Ponlo en el archivo de la escena: `inspect` no acepta -r y usa lo que diga la escena.
m.config.pixel_width, m.config.pixel_height = 1080, 1920
m.config.frame_rate = 30

m.config.background_color = "#F4F1EA"   # papel claro; cámbialo por el fondo del estilo del tema
INK = "#1F2430"
ACENTO = "#2F6FED"                       # UN acento con significado (aquí: "el dato avanza")


class Flujo(m.Scene):
    def construct(self) -> None:
        etiquetas = ["Datos", "Modelo", "API"]
        cajas = []
        for txt in etiquetas:
            r = m.RoundedRectangle(width=6.0, height=1.6, corner_radius=0.12, color=INK, stroke_width=5,
                                   fill_color="#FFFFFF", fill_opacity=1)
            t = m.Text(txt, font="Anton", font_size=60, color=INK)
            cajas.append(m.VGroup(r, t))
        pila = m.VGroup(*cajas).arrange(m.DOWN, buff=1.3).move_to([0, 0.4, 0])
        flechas = [m.Arrow(cajas[i].get_bottom(), cajas[i + 1].get_top(), buff=0.1, color=ACENTO, stroke_width=8)
                   for i in range(len(cajas) - 1)]

        for i, c in enumerate(cajas):
            self.play(m.FadeIn(c, shift=m.UP * 0.3), run_time=0.5)
            if i < len(flechas):
                self.play(m.Create(flechas[i]), run_time=0.4)
        self.play(m.Indicate(cajas[-1], color=ACENTO), run_time=0.6)
        self.wait(0.6)
