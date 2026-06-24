from manim import *

class FormulaYGraficaGradiente(Scene):
    def construct(self):
        # CONFIGURACIÓN GENERAL
        eta_tracker = ValueTracker(0.1) # Controla el tamaño del paso (eta)
        w_tracker = ValueTracker(2.0)    # Controla la inclinación inicial de la regla
        
        # --- PARTE 1: LA FÓRMULA ---
        formula = VGroup(
            Text("w"), Text(":="), Text("w"), Text("-"), Text("η"), 
            Text("1/n ∑"), Text("(w xᵢ + b - yᵢ)"), Text("xᵢ")
        ).arrange(RIGHT, buff=0.15).scale(1.2).to_corner(UL, buff=0.5)

        explicaciones_texto = [
            "1. El Ajuste:\nLa nueva inclinación de la regla de madera.",
            "2. La Bajada de la Montaña:\nAsegura ir en contra del error (hacia abajo).",
            "3. La Perilla de Fuerza (Learning Rate):\nQué tan grande será el paso.",
            "4. El Promedio de Voces:\nRevisando todas las notas del cuaderno.",
            "5. El Hilo de Error:\nLo que la regla creyó vs lo que realmente pasó.",
            "6. Multiplicador de Culpabilidad:\nLos días de sol que causaron este error."
        ]

        # --- PARTE 2: EL GRÁFICO ---
        ejes = Axes(
            x_range=[0, 10, 2], y_range=[0, 100, 20],
            axis_config={"include_tip": False}
        ).scale(0.7).to_corner(DL, buff=0.5)
        
        etiquetas_ejes = ejes.get_axis_labels(
            x_label=Text("Días de Sol", font_size=20),
            y_label=Text("Fruta", font_size=20)
        )
        
        # Datos de fruta del robot (puntos)
        datos = VGroup(*[
            Dot(point=ejes.c2p(x, y), color=ORANGE, radius=0.08)
            for x, y in [(2, 35), (4, 50), (6, 68), (8, 85)]
        ])
        etiqueta_datos = Text("Datos de Fruta", font_size=20, color=ORANGE).next_to(datos, UR)

        # Regla de Madera (La línea base del robot)
        linea_regla = always_redraw(lambda: 
            ejes.plot(lambda x: w_tracker.get_value() * x + 10, color=DARK_BROWN)
        )
        etiqueta_regla = always_redraw(lambda: 
            Text("Regla de Madera", font_size=20, color=DARK_BROWN)
            .next_to(linea_regla, RIGHT)
        )

        # Hilos de Error (Las líneas verticales)
        hilos_error = always_redraw(lambda: VGroup(*[
            DashedLine(
                start=p.get_center(),
                end=ejes.c2p(ejes.p2c(p.get_center())[0], w_tracker.get_value() * ejes.p2c(p.get_center())[0] + 10),
                color=RED, stroke_width=2
            )
            for p in datos
        ]))

        # --- PARTE 3: VISUALIZACIONES EXPLICATIVAS (INSETS) ---
        # 3.2. Medidor de Equivocaciones
        ejes_error = Axes(x_range=[-3, 3], y_range=[0, 10], axis_config={"include_tip": False}).scale(0.3)
        parabola = ejes_error.plot(lambda x: x**2, color=RED)
        pelota = always_redraw(lambda: Dot(point=ejes_error.c2p(w_tracker.get_value()-2, (w_tracker.get_value()-2)**2), color=RED))
        medidor_insets = VGroup(ejes_error, parabola, pelota).to_corner(UR, buff=0.5)
        etiqueta_medidor = Text("Medidor de Equivocaciones", font_size=24).next_to(medidor_insets, DOWN)

        # 3.3. Perilla de Fuerza
        perilla = VGroup(
            Circle(radius=0.5, color=YELLOW),
            Line(start=ORIGIN, end=[0.4, 0, 0], color=YELLOW)
        ).move_to(medidor_insets).shift(DOWN*1.5)
        etiqueta_perilla = Text("Perilla η (Fuerza)", font_size=20, color=YELLOW).next_to(perilla, DOWN)

        # --- PARTE 4: ANIMACIÓN ---
        self.play(Write(formula), Write(ejes), Write(etiquetas_ejes), Write(datos), Write(linea_regla), Write(etiqueta_regla))
        self.wait(1)

        # 1. El Ajuste
        self.explicar_factor(formula[0:3], explicaciones_texto[0], BLUE)
        # 2. La Bajada (-)
        self.explicar_factor(formula[3], explicaciones_texto[1], RED)
        self.play(FadeIn(medidor_insets), FadeIn(etiqueta_medidor))
        self.play(w_tracker.animate.set_value(1.8), pelota.animate.set_color(GREEN)) # Mueve la pelota y cambia regla
        self.wait(1)

        # 3. La Perilla (η)
        self.explicar_factor(formula[4], explicaciones_texto[2], YELLOW)
        self.play(FadeIn(perilla), FadeIn(etiqueta_perilla))
        self.play(perilla.animate.rotate(PI/4), eta_tracker.animate.set_value(0.3)) # Gira la perilla
        self.wait(1)

        # 4. El Promedio (1/n ∑)
        self.explicar_factor(formula[5], explicaciones_texto[3], GREEN)
        self.play(FadeIn(hilos_error)) # Muestra todos los hilos
        self.wait(1)

        # 5. El Hilo de Error
        self.explicar_factor(formula[6], explicaciones_texto[4], ORANGE)
        self.play(FadeOut(perilla), FadeOut(etiqueta_perilla), FadeOut(medidor_insets), FadeOut(etiqueta_medidor))
        self.play(hilos_error[2].animate.set_color(ORANGE).scale(1.5), FadeIn(etiqueta_datos))
        self.wait(1)

        # 6. Multiplicador de Culpabilidad (x_i)
        self.explicar_factor(formula[7], explicaciones_texto[5], PURPLE)
        for i in [2, 3]: # Resalta los puntos con x mayor
             self.play(hilos_error[i].animate.scale(1.2).set_color(PURPLE))
        self.play(w_tracker.animate.set_value(2.3)) # ¡Giro final de w!
        self.wait(2)

    def explicar_factor(self, objetivo, texto_explicativo, color_explicacion):
        # Método auxiliar para resaltar la fórmula y mostrar explicación
        self.play(objetivo.animate.set_color(color_explicacion).scale(1.3))
        desc = Text(texto_explicativo, font_size=28, color=color_explicacion).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(desc))
        self.wait(2.5)
        self.play(objetivo.animate.set_color(WHITE).scale(1 / 1.3), FadeOut(desc))