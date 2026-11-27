import numpy as np

class SimulacionModelo:
    """
    Clase Modelo: Contiene toda la lógica matemática y estadística de la simulación.
    No realiza impresiones en consola ni genera gráficos directamente.
    """

    def generar_uniformes(self, n: int = 10000, semilla: int = 42) -> tuple:
        """
        Algoritmo 1: Genera N variables aleatorias con distribución Uniforme U(0,1)
        y calcula su media y varianza.
        """
        # Fijamos una semilla para que los resultados sean reproducibles al hacer pruebas
        np.random.seed(semilla)
        
        # Generamos un arreglo de N números pseudoaleatorios en el intervalo [0, 1)
        u = np.random.uniform(0.0, 1.0, n)
        
        # Calculamos medidas estadísticas experimentales de la muestra uniforme
        media_u = np.mean(u)
        varianza_u = np.var(u, ddof=1)  # ddof=1 aplica varianza muestral (N-1)
        
        return u, media_u, varianza_u

    def aplicar_transformada_inversa(self, u: np.ndarray, lambd: float) -> np.ndarray:
        """
        Algoritmo 2: Transforma una muestra uniforme U(0,1) en una muestra Exponencial
        mediante la función inversa de la distribución acumulada: X = -ln(1 - U) / lambda.
        """
        # Validación matemática: la tasa de ocurrencia (lambda) debe ser estrictamente positiva
        if lambd <= 0:
            raise ValueError("El parámetro lambda debe ser mayor que cero.")
        
        # Aplicamos la fórmula de la Transformada Inversa de forma vectorizada con NumPy
        x = -np.log(1.0 - u) / lambd
        
        return x

    def calcular_densidad_teorica(self, x_valores: np.ndarray, lambd: float) -> np.ndarray:
        """
        Algoritmo 3 (parte matemática): Evalúa la función de densidad de probabilidad (PDF)
        teórica de la distribución exponencial: f(x) = lambda * e^(-lambda * x).
        """
        return lambd * np.exp(-lambd * x_valores)

    def comparar_estadisticas(self, x: np.ndarray, lambd: float) -> dict:
        """
        Algoritmo 4: Calcula y compara las medidas experimentales contra las teóricas,
        determinando el error porcentual de cada una.
        """
        # 1. Cálculos experimentales (a partir de los datos simulados)
        media_exp = np.mean(x)
        varianza_exp = np.var(x, ddof=1)
        
        # 2. Cálculos teóricos (fórmulas exactas de la distribución exponencial)
        media_teo = 1.0 / lambd
        varianza_teo = 1.0 / (lambd ** 2)
        
        # 3. Cálculo de errores porcentuales relativos: |Teórico - Experimental| / Teórico * 100
        error_media = (abs(media_teo - media_exp) / media_teo) * 100
        error_varianza = (abs(varianza_teo - varianza_exp) / varianza_teo) * 100
        
        # Retornamos un diccionario estructurado para que el Controlador lo envíe a la Vista
        return {
            "lambda": lambd,
            "media_teo": media_teo,
            "media_exp": media_exp,
            "error_media_%": error_media,
            "varianza_teo": varianza_teo,
            "varianza_exp": varianza_exp,
            "error_varianza_%": error_varianza
        }
