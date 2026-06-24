from manim import *

class RobotGranjero(Scene):
    def construct(self):
        # --- Configuración inicial de la gráfica ---
        # Configuramos los ejes para que usen Text en lugar de MathTex para los números
        axes = Axes(
            x_range=[0, 7, 1],
            y_range=[0, 15, 2],
            x_length=8,
            y_length=5,
            axis_config={"color": WHITE},
            x_axis_config={
                "numbers_to_include": np.arange(1, 7, 1),
                "label_constructor": Text,
            },
            y_axis_config={
                "numbers_to_include": np.arange(2, 15, 2),
                "label_constructor": Text,
            },
        )
        
        etiquetas = axes.get_axis_labels(
            x_label=Text("Días de Sol", font_size=24), 
            y_label=Text("Kilos de Fruta", font_size=24)
        )
        
        self.play(Create(axes), FadeIn(etiquetas))
        self.wait(1)

        # --- Paso 1: El cuaderno de recuerdos (Los Datos) ---
        titulo = Text("Paso 1: El Cuaderno de Recuerdos", font_size=32).to_edge(UP)
        self.play(Write(titulo))

        datos = [(2, 4), (4, 8), (6, 12)]
        puntos = VGroup(*[Dot(axes.c2p(x, y), color=YELLOW, radius=0.1) for x, y in datos])
        
        for punto in puntos:
            self.play(GrowFromCenter(punto), run_time=0.5)
        self.wait(1)

        # --- Paso 2: El primer intento a ciegas (La regla loca) ---
        self.play(Transform(titulo, Text("Paso 2: La regla loca (Intento a ciegas)", font_size=32).to_edge(UP)))
        
        # Cambiamos MathTex por Text
        formula = Text("y = wx + b", font_size=36).to_corner(UL)
        self.play(Write(formula))

        # Usamos ValueTrackers para poder animar el movimiento de la línea más adelante
        w = ValueTracker(0) # Inclinación inicial cero
        b = ValueTracker(2) # Altura inicial 2

        # La línea se redibujará automáticamente si w o b cambian
        regla = always_redraw(lambda: axes.plot(
            lambda x: w.get_value() * x + b.get_value(), 
            color=RED, 
            x_range=[0, 6.5]
        ))
        
        self.play(Create(regla))
        self.wait(1)

        # --- Paso 3: Medir los "¡Ups!" (El Error) ---
        self.play(Transform(titulo, Text("Paso 3: Medir el Error (Distancia vertical)", font_size=32).to_edge(UP)))

        lineas_error = always_redraw(lambda: VGroup(*[
            DashedLine(
                start=axes.c2p(x, y),
                end=axes.c2p(x, w.get_value() * x + b.get_value()),
                color=RED_B
            ) for x, y in datos
        ]))

        self.play(Create(lineas_error))
        self.wait(2)

        # --- Paso 4: Ajustar la regla (El Aprendizaje) ---
        self.play(Transform(titulo, Text("Paso 4: Ajustar la regla (Aprendizaje)", font_size=32).to_edge(UP)))
        
        # Cambiamos MathTex por Text para la actualización de la fórmula
        formula_final = Text("y = 2x + 0", font_size=36).to_corner(UL)
        self.play(Transform(formula, formula_final))

        # Animamos la línea cambiando los valores de w y b hacia la regla perfecta
        self.play(
            w.animate.set_value(2),
            b.animate.set_value(0),
            run_time=4,
            rate_func=there_and_back_with_pause # Simula que el robot intenta y ajusta
        )
        self.play(
            w.animate.set_value(2),
            b.animate.set_value(0),
            run_time=2
        )
        
        # La regla ahora es perfecta, los errores son cero
        self.play(regla.animate.set_color(GREEN))
        self.wait(1)

        # --- Paso 5: ¡La conclusión súper veloz! ---
        self.play(Transform(titulo, Text("Paso 5: Predicción rápida", font_size=32).to_edge(UP)))
        self.play(FadeOut(lineas_error))

        # Simulando el nuevo mes con 5 días de sol
        x_pred = 5
        y_pred = 10
        
        linea_x = DashedLine(axes.c2p(x_pred, 0), axes.c2p(x_pred, y_pred), color=BLUE)
        linea_y = DashedLine(axes.c2p(x_pred, y_pred), axes.c2p(0, y_pred), color=BLUE)
        punto_pred = Dot(axes.c2p(x_pred, y_pred), color=BLUE, radius=0.15)
        
        texto_pred = Text("5 días de sol = 10 kilos", font_size=24, color=BLUE).next_to(punto_pred, DR)

        self.play(Create(linea_x))
        self.play(Create(linea_y))
        self.play(GrowFromCenter(punto_pred), FadeIn(texto_pred))
        self.wait(3)
