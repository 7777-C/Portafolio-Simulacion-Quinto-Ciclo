from modelo.simulacion_modelo import SimulacionModelo
from vista.simulacion_vista import SimulacionVista

class SimulacionControlador:
    """
    Clase Controlador: Orquesta el flujo completo de la Práctica Nro. 09.
    Conecta las peticiones hacia el Modelo y envía los resultados procesados a la Vista.
    """

    def __init__(self):
        self.modelo = SimulacionModelo()
        self.vista = SimulacionVista()

    def ejecutar_practica(self):
        """Ejecuta las simulaciones requeridas en la guía y la actividad complementaria."""
        
        # Tamaños de muestra exigidos en la Sección 6: N = 1000, 5000, 10000
        tamanos_candidatos = [1000, 5000, 10000]

        # =========================================================================
        # PARTE 1: Distribución Objetivo Principal f(x) = 2x en [0, 1] (M = 2)
        # =========================================================================
        resultados_lineal = []
        for n in tamanos_candidatos:
            res = self.modelo.ejecutar_aceptacion_rechazo(
                n_candidatos=n, 
                tipo_distribucion="lineal", 
                semilla=42
            )
            resultados_lineal.append(res)

        # Mostramos tabla comparativa para N = 1000, 5000 y 10000
        self.vista.mostrar_tabla_resultados(
            resultados_lineal, 
            "RESULTADOS PRINCIPALES: DISTRIBUCIÓN f(x) = 2x (M = 2, Eficiencia Teórica = 50%)"
        )

        # Generamos curva teórica y graficamos el caso más representativo (N = 10,000)
        x_teo_lin, y_teo_lin = self.modelo.calcular_curva_teorica("lineal")
        res_10k_lin = resultados_lineal[-1]  # Último elemento (N = 10,000)
        
        # Gráfica 1: Puntos aceptados vs rechazados (Objetivo 4)
        self.vista.graficar_aceptados_rechazados(res_10k_lin, x_teo_lin, y_teo_lin)
        # Gráfica 2: Histograma de aceptados vs curva teórica (Sección 6)
        self.vista.graficar_histograma_y_curva(res_10k_lin, x_teo_lin, y_teo_lin)

        # =========================================================================
        # PARTE 2: Actividad Complementaria f(x) = 3x^2 en [0, 1] (M = 3)
        # =========================================================================
        resultados_cuadratica = []
        for n in tamanos_candidatos:
            res = self.modelo.ejecutar_aceptacion_rechazo(
                n_candidatos=n, 
                tipo_distribucion="cuadratica", 
                semilla=42
            )
            resultados_cuadratica.append(res)

        # Mostramos tabla comparativa para la segunda distribución
        self.vista.mostrar_tabla_resultados(
            resultados_cuadratica, 
            "ACTIVIDAD COMPLEMENTARIA: DISTRIBUCIÓN f(x) = 3x² (M = 3, Eficiencia Teórica = 33.33%)"
        )

        # Generamos curva teórica y graficamos para N = 10,000
        x_teo_cuad, y_teo_cuad = self.modelo.calcular_curva_teorica("cuadratica")
        res_10k_cuad = resultados_cuadratica[-1]

        # Gráfica 3: Puntos aceptados vs rechazados para f(x) = 3x^2
        self.vista.graficar_aceptados_rechazados(res_10k_cuad, x_teo_cuad, y_teo_cuad)
        # Gráfica 4: Histograma vs curva teórica para f(x) = 3x^2
        self.vista.graficar_histograma_y_curva(res_10k_cuad, x_teo_cuad, y_teo_cuad)
