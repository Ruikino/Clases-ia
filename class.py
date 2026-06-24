from manim import *

class RobotGranjero(Scene):
    def construct(self):
        # --- Configuración inicial de la gráfica ---
        axes = Axes(
            x_range=[0, 8, 1], 
            y_range=[0, 14, 2],
            x_length=8,
            y_length=5,
            axis_config={"color": WHITE},
            x_axis_config={"numbers_to_include": np.arange(1, 8, 1)},
            y_axis_config={"numbers_to_include": np.arange(2, 14, 2)},
        )
        
        etiquetas = axes.get_axis_labels(
            x_label=Text("Días de Sol", font_size=20), 
            y_label=Text("Kilos de Fruta", font_size=20)
        )
        
        self.play(Create(axes), FadeIn(etiquetas))
        self.wait(1)

        # --- Paso 1: El cuaderno de recuerdos (Los Datos) ---
        titulo = Text("Paso 1: El Cuaderno de Recuerdos", font_size=32).to_edge(UP)
        self.play(Write(titulo))

        # CORRECCIÓN: Eliminamos la palabra "Mes" por completo para evitar ruidos visuales o confusiones
        datos = [
            (3, 4, "2 días, 4 kg"), 
            (5, 8, "4 días, 8 kg"), 
            (7, 12, "6 días, 12 kg")
        ]
        
        puntos = VGroup()
        etiquetas_datos = VGroup()
        
        for x, y, texto in datos:
            punto = Dot(axes.c2p(x, y), color=YELLOW, radius=0.1)
            etiqueta = Text(texto, font_size=14).next_to(punto, UP, buff=0.2)
            puntos.add(punto)
            etiquetas_datos.add(etiqueta)
            self.play(GrowFromCenter(punto), FadeIn(etiqueta), run_time=0.6)
        
        self.wait(1)

        # --- Paso 2: El primer intento a ciegas (La regla loca) ---
        self.play(Transform(titulo, Text("Paso 2: La regla loca (Intento a ciegas)", font_size=32).to_edge(UP)))
        
        formula = MathTex("y = wx + b", font_size=36).to_corner(UL)
        self.play(Write(formula))

        # Regla inicial loca: No importa el sol, siempre 2 kilos (y = 0x + 2)
        w = ValueTracker(0) 
        b = ValueTracker(2) 

        regla = always_redraw(lambda: axes.plot(
            lambda x: w.get_value() * x + b.get_value(), 
            color=RED, 
            x_range=[0, 7.5]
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
            ) for x, y, _ in datos
        ]))

        self.play(Create(lineas_error))
        self.wait(2)

        # --- Paso 4: Ajustar la regla (El Aprendizaje) ---
        self.play(Transform(titulo, Text("Paso 4: Ajustar la regla (Aprendizaje)", font_size=32).to_edge(UP)))
        
        # El robot ajusta w y b gradualmente hasta llegar a la regla perfecta (y = 2x + 0)
        self.play(
            w.animate.set_value(2),
            b.animate.set_value(0),
            run_time=3,
            rate_func=smooth
        )
        
        self.play(Transform(formula, MathTex("y = 2x + 0", font_size=36).to_corner(UL)))
        self.play(regla.animate.set_color(GREEN))
        self.wait(1)

        # --- Paso 5: ¡La conclusión súper veloz! ---
        self.play(Transform(titulo, Text("Paso 5: Predicción rápida", font_size=32).to_edge(UP)))
        self.play(FadeOut(lineas_error))

        # El nuevo mes con 5 días de sol
        x_pred = 5
        y_pred = 10
        
        linea_x = DashedLine(axes.c2p(x_pred, 0), axes.c2p(x_pred, y_pred), color=BLUE)
        linea_y = DashedLine(axes.c2p(x_pred, y_pred), axes.c2p(0, y_pred), color=BLUE)
        punto_pred = Dot(axes.c2p(x_pred, y_pred), color=BLUE, radius=0.15)
        
        texto_pred = Text("¡5 días = 10 kg!", font_size=20, color=BLUE).next_to(punto_pred, DR)

        self.play(Create(linea_x), Create(linea_y))
        self.play(GrowFromCenter(punto_pred), FadeIn(texto_pred))
        self.wait(3)