import numpy as np
from modelo.simulacion_modelo import SimulacionModelo
from vista.simulacion_vista import SimulacionVista

class SimulacionControlador:
    """
    Clase Controlador: Coordina el flujo de ejecución de la práctica.
    Recibe peticiones, invoca al Modelo para procesar datos y envía resultados a la Vista.
    """

    def __init__(self):
        # Instanciamos el Modelo y la Vista
        self.modelo = SimulacionModelo()
        self.vista = SimulacionVista()

    def ejecutar_practica(self):
        """Ejecuta secuencialmente los 5 algoritmos establecidos en la guía de práctica."""
        
        # --- PASO 1: Generación de variables aleatorias uniformes (N = 10,000) ---
        u, media_u, varianza_u = self.modelo.generar_uniformes(n=10000)
        self.vista.mostrar_resultados_uniformes(u, media_u, varianza_u)

        # --- PASO 2: Aplicación de la Transformada Inversa (lambda = 0.5) ---
        lambda_base = 0.5
        x_base = self.modelo.aplicar_transformada_inversa(u, lambda_base)
        self.vista.mostrar_muestra_exponencial(x_base, lambda_base)

        # --- PASO 3: Construcción del histograma y comparación teórica ---
        # Creamos un vector ordenado de puntos X desde 0 hasta el máximo valor generado
        x_teo = np.linspace(0, np.max(x_base), 500)
        y_teo = self.modelo.calcular_densidad_teorica(x_teo, lambda_base)
        self.vista.graficar_comparacion_teorica(x_base, x_teo, y_teo, lambda_base)

        # --- PASO 4 y 5: Experimentación con diferentes tasas lambda [0.5, 1.0, 2.0] ---
        tasas_lambda = [0.5, 1.0, 2.0]
        resultados_estadisticos = []
        muestras_por_lambda = {}

        for lambd in tasas_lambda:
            # Generamos la muestra exponencial reutilizando los mismos uniformes U
            x_actual = self.modelo.aplicar_transformada_inversa(u, lambd)
            muestras_por_lambda[lambd] = x_actual
            
            # Calculamos estadísticas experimentales, teóricas y errores porcentuales
            stats = self.modelo.comparar_estadisticas(x_actual, lambd)
            resultados_estadisticos.append(stats)

        # Mostramos la tabla comparativa completa (Paso 4) y la gráfica múltiple (Paso 5)
        self.vista.mostrar_tabla_estadisticas(resultados_estadisticos)
        self.vista.graficar_comparacion_lambdas(muestras_por_lambda)
