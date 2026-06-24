from manim import *
import numpy as np

# =====================================================================
# ESCENA 1: LA MECÁNICA DEL ERROR (Los cuadrados y la sumatoria)
# =====================================================================
class FuncionDeCostoMSE(Scene):
    def construct(self):
        # --- 1. Configuración de Ejes (Alineados a la izquierda) ---
        axes = Axes(
            x_range=[0, 6, 1],
            y_range=[0, 10, 2],
            x_length=6,
            y_length=5,
            axis_config={"color": WHITE},
        ).shift(DOWN * 0.5 + LEFT * 3)
        
        x_labels = VGroup()
        for x in range(1, 6):
            label = Text(str(x), font_size=20).next_to(axes.c2p(x, 0), DOWN)
            x_labels.add(label)
            
        y_labels = VGroup()
        for y in range(2, 11, 2):
            label = Text(str(y), font_size=20).next_to(axes.c2p(0, y), LEFT)
            y_labels.add(label)

        etiquetas_ejes = axes.get_axis_labels(
            x_label=Text("Dias", font_size=20), 
            y_label=Text("Kilos", font_size=20)
        )
        
        self.play(Create(axes), Write(etiquetas_ejes), FadeIn(x_labels), FadeIn(y_labels))

        # --- 2. Los Datos Reales (Los Recuerdos) ---
        x_vals = [1, 3, 5]
        y_vals = [3, 5, 8]
        
        puntos = VGroup()
        for x, y in zip(x_vals, y_vals):
            punto = Dot(axes.c2p(x, y), color=YELLOW, radius=0.1)
            puntos.add(punto)
            
        self.play(FadeIn(puntos, shift=UP))
        self.wait(0.5)

        # --- 3. La Predicción a Ciegas ---
        w = 1.2
        b = 1
        linea_prediccion = axes.plot(lambda x: w * x + b, color=RED, x_range=[0.5, 5.5])
        
        self.play(Create(linea_prediccion))
        self.wait(1)

        # --- PANEL DE EXPLICACIÓN (Lado Derecho) ---
        titulo_panel = Text("Calculando el Error", font_size=30, color=BLUE).move_to(RIGHT * 3.5 + UP * 2.5)
        self.play(Write(titulo_panel))

        # --- 4. Construyendo visualmente y matemáticamente ---
        hilos = VGroup()
        cuadrados = VGroup()
        areas_matematicas = [] 
        
        for x, y in zip(x_vals, y_vals):
            y_pred = w * x + b
            p_real = axes.c2p(x, y)
            p_pred = axes.c2p(x, y_pred)
            
            error_real = y_pred - y
            area_real = error_real ** 2
            areas_matematicas.append(area_real)
            
            hilo = DashedLine(p_real, p_pred, color=WHITE)
            hilos.add(hilo)
            
            vector_distancia = p_pred - p_real
            distancia_pantalla = np.linalg.norm(vector_distancia)
            cuadrado = Square(side_length=distancia_pantalla, color=BLUE, fill_opacity=0.3)
            cuadrado.move_to(p_real + vector_distancia / 2)
            cuadrado.shift(RIGHT * distancia_pantalla / 2)
            cuadrados.add(cuadrado)

        # PASO A: El Hilo
        paso1_texto = Text("1. Medir error (y - pred)", font_size=20).next_to(titulo_panel, DOWN, aligned_edge=LEFT, buff=0.5)
        self.play(Write(paso1_texto))
        self.play(Create(hilos), run_time=1.5)
        
        # PASO B: El Cuadrado
        paso2_texto = Text("2. Al cuadrado (Area)", font_size=20).next_to(paso1_texto, DOWN, aligned_edge=LEFT, buff=0.4)
        self.play(Write(paso2_texto))
        self.play(DrawBorderThenFill(cuadrados), run_time=1.5)
        self.wait(0.5)

        # PASO C: La Sumatoria Numérica
        paso3_texto = Text("3. Sumar las áreas (Σ)", font_size=20).next_to(paso2_texto, DOWN, aligned_edge=LEFT, buff=0.4)
        self.play(Write(paso3_texto))
        
        cuadrados_copia = cuadrados.copy()
        grupo_suma = VGroup(*[c.copy().scale(0.6) for c in cuadrados]).arrange(RIGHT, buff=0.7).next_to(paso3_texto, DOWN, buff=0.3).align_to(paso3_texto, LEFT)
        
        self.play(ReplacementTransform(cuadrados_copia, grupo_suma), run_time=2)
        
        textos_areas = VGroup()
        for i, sq in enumerate(grupo_suma):
            val_texto = Text(f"{areas_matematicas[i]:.2f}", font_size=18).next_to(sq, DOWN, buff=0.15)
            textos_areas.add(val_texto)
            
        self.play(FadeIn(textos_areas))
        
        signos = VGroup(
            Text("+", font_size=20).move_to((grupo_suma[0].get_right() + grupo_suma[1].get_left()) / 2),
            Text("+", font_size=20).move_to((grupo_suma[1].get_right() + grupo_suma[2].get_left()) / 2),
            Text("=", font_size=20).next_to(grupo_suma[2], RIGHT, buff=0.2)
        )
        
        suma_total = sum(areas_matematicas)
        resultado_suma = Text(f"{suma_total:.2f}", font_size=22, color=YELLOW).next_to(signos[2], RIGHT, buff=0.2)
        
        self.play(Write(signos))
        self.play(Write(resultado_suma))
        self.wait(1)

        # PASO D: El Promedio
        paso4_texto = Text("4. Dividir entre n=3", font_size=20).next_to(grupo_suma, DOWN, aligned_edge=LEFT, buff=0.8)
        self.play(Write(paso4_texto))
        
        operacion_division = Text(f"{suma_total:.2f} / 3", font_size=22).next_to(paso4_texto, RIGHT, buff=0.5)
        self.play(Write(operacion_division))
        self.wait(1)

        # --- 5. La Conclusión Final ---
        mse_final = suma_total / len(x_vals)
        formula_final = VGroup(
            Text("J(w,b) =", font_size=30),
            Text(f"{mse_final:.2f}", font_size=30, color=GREEN)
        ).arrange(RIGHT, buff=0.2).next_to(paso4_texto, DOWN, buff=0.6).align_to(paso4_texto, LEFT)
        
        self.play(Write(formula_final))
        
        caja_formula = SurroundingRectangle(formula_final, color=GREEN, buff=0.2)
        self.play(Create(caja_formula))
        self.wait(3)


# =====================================================================
# ESCENA 2: EL PAISAJE DE OPTIMIZACIÓN (La Parábola del MSE)
# =====================================================================
class PaisajeDeOptimizacion(Scene):
    def construct(self):
        # --- 1. Configuración de Ejes ---
        axes = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 20, 5],
            x_length=7,
            y_length=5,
            axis_config={"color": WHITE},
        ).shift(DOWN * 0.5)

        etiquetas_ejes = axes.get_axis_labels(
            x_label=Text("Valor de la regla (w)", font_size=20),
            y_label=Text("Error Total (MSE)", font_size=20)
        )

        titulo = Text("La Forma Gráfica del MSE", font_size=32, color=BLUE).to_edge(UP)

        self.play(Write(titulo))
        self.play(Create(axes), Write(etiquetas_ejes))

        # --- 2. La Parábola (Función de Costo) ---
        # Representación ilustrativa de la curva de error
        curva_costo = axes.plot(lambda w: 3 * (w - 2.5)**2 + 1, color=BLUE)
        etiqueta_curva = Text("Forma de tazón", font_size=20, color=BLUE).next_to(curva_costo, UR, buff=-1.5)

        self.play(Create(curva_costo), Write(etiqueta_curva))
        self.wait(1)

        # --- 3. El punto de inicio (Alta equivocación) ---
        w_inicial = 0.5
        punto_robot = Dot(axes.c2p(w_inicial, 3 * (w_inicial - 2.5)**2 + 1), color=RED, radius=0.15)
        texto_robot = Text("Primer intento\n(Mucho error)", font_size=18, color=RED).next_to(punto_robot, RIGHT)

        self.play(FadeIn(punto_robot, scale=0.5), Write(texto_robot))
        self.wait(1.5)

        # --- 4. El "Viaje" hacia la solución (Gradiente Descendente) ---
        w_ideal = 2.5
        punto_ideal = Dot(axes.c2p(w_ideal, 3 * (w_ideal - 2.5)**2 + 1), color=GREEN, radius=0.15)
        
        self.play(FadeOut(texto_robot))
        
        # Animamos al robot "bajando la colina"
        self.play(
            MoveAlongPath(punto_robot, axes.plot(lambda w: 3 * (w - 2.5)**2 + 1, x_range=[0.5, 2.5])),
            run_time=3,
            rate_func=smooth # Simula cómo frena al acercarse al fondo
        )
        self.play(Transform(punto_robot, punto_ideal))
        self.wait(0.5)

        # --- 5. La Conclusión ---
        texto_meta = Text("¡Mínimo Global!\n(El mejor modelo)", font_size=22, color=GREEN).next_to(punto_robot, DOWN, buff=0.3)
        self.play(Write(texto_meta))
        self.wait(3)