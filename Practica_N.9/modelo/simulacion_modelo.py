import numpy as np
from scipy import stats

class SimulacionModelo:
    """
    Clase Modelo: Encapsula toda la lógica matemática, probabilística y estadística
    del método de Aceptación-Rechazo de Von Neumann.
    No realiza impresiones en consola ni genera gráficos directamente.
    """

    def ejecutar_aceptacion_rechazo(
        self, 
        n_candidatos: int, 
        tipo_distribucion: str = "lineal", 
        semilla: int = 42
    ) -> dict:
        """
        Implementa el algoritmo de Aceptación-Rechazo de Von Neumann paso a paso.
        
        Parámetros:
        - n_candidatos (N): Cantidad total de pares candidatos (X, U) a generar.
        - tipo_distribucion: 
            * 'lineal' -> f(x) = 2x en [0, 1], g(x) = 1, M = 2, Eficiencia teórica = 50%
            * 'cuadratica' -> f(x) = 3x^2 en [0, 1], g(x) = 1, M = 3, Eficiencia teórica = 33.33%
        - semilla: Semilla para reproducibilidad de los números pseudoaleatorios.
        """
        # Fijamos semilla para reproducibilidad en las pruebas de laboratorio
        np.random.seed(semilla)

        # 1. Definición de parámetros según la distribución objetivo elegida (Sección 5.1)
        if tipo_distribucion == "lineal":
            # Distribución objetivo principal: f(x) = 2x, 0 <= x <= 1
            m_constante = 2.0
            eficiencia_teorica = (1.0 / m_constante) * 100.0  # 50.0%
        elif tipo_distribucion == "cuadratica":
            # Actividad complementaria: f(x) = 3x^2, 0 <= x <= 1
            m_constante = 3.0
            eficiencia_teorica = (1.0 / m_constante) * 100.0  # 33.33%
        else:
            raise ValueError("Tipo de distribución no soportado. Use 'lineal' o 'cuadratica'.")

        # 2. Generación de N candidatos X ~ g(x) = U(0,1) y N variables de decisión U ~ U(0,1)
        # Usamos scipy.stats.uniform.rvs para cumplir con el uso de SciPy indicado en la guía
        x_candidatos = stats.uniform.rvs(loc=0.0, scale=1.0, size=n_candidatos)
        u_decision = stats.uniform.rvs(loc=0.0, scale=1.0, size=n_candidatos)

        # 3. Evaluación de la función objetivo f(X) y la función propuesta g(X)
        if tipo_distribucion == "lineal":
            f_x = 2.0 * x_candidatos
        else:
            f_x = 3.0 * (x_candidatos ** 2)

        # La distribución propuesta es Uniforme en [0, 1], por lo que su densidad es g(x) = 1
        g_x = np.ones_like(x_candidatos)

        # 4. Cálculo de la razón de aceptación: R = f(X) / (M * g(X))
        # Nota: Para f(x)=2x y M=2, R = 2X / (2*1) = X. Para f(x)=3x^2 y M=3, R = 3X^2 / (3*1) = X^2.
        razon_aceptacion = f_x / (m_constante * g_x)

        # 5. Criterio de aceptación: U <= R
        mascara_aceptados = u_decision <= razon_aceptacion
        mascara_rechazados = ~mascara_aceptados

        # Separamos los valores aceptados y rechazados (también guardamos sus alturas U*M*g(X) para graficar)
        x_aceptados = x_candidatos[mascara_aceptados]
        u_aceptados = u_decision[mascara_aceptados] * m_constante  # Escalado al rectángulo [0, M]

        x_rechazados = x_candidatos[mascara_rechazados]
        u_rechazados = u_decision[mascara_rechazados] * m_constante  # Escalado al rectángulo [0, M]

        # 6. Conteo de aceptados, rechazados y cálculo de eficiencia experimental E = (NA / NG) * 100
        n_aceptados = int(np.sum(mascara_aceptados))
        n_rechazados = int(np.sum(mascara_rechazados))
        eficiencia_experimental = (n_aceptados / n_candidatos) * 100.0
        error_eficiencia = abs(eficiencia_teorica - eficiencia_experimental)

        return {
            "tipo": tipo_distribucion,
            "n_candidatos": n_candidatos,
            "m_constante": m_constante,
            "aceptados": n_aceptados,
            "rechazados": n_rechazados,
            "eficiencia_teo": eficiencia_teorica,
            "eficiencia_exp": eficiencia_experimental,
            "error_abs_%": error_eficiencia,
            "x_aceptados": x_aceptados,
            "u_aceptados": u_aceptados,
            "x_rechazados": x_rechazados,
            "u_rechazados": u_rechazados
        }

    def calcular_curva_teorica(self, tipo_distribucion: str = "lineal", puntos: int = 300) -> tuple:
        """
        Genera los puntos (x, f(x)) de la función de densidad de probabilidad teórica
        en el dominio [0, 1] para superponerla sobre los histogramas y gráficas de dispersión.
        """
        x_vals = np.linspace(0.0, 1.0, puntos)
        if tipo_distribucion == "lineal":
            y_vals = 2.0 * x_vals
        elif tipo_distribucion == "cuadratica":
            y_vals = 3.0 * (x_vals ** 2)
        else:
            raise ValueError("Tipo de distribución no soportado.")
        return x_vals, y_vals
