import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

class SimulacionVista:
    """
    Clase Vista: Se encarga de mostrar resultados numéricos en consola (usando Pandas)
    y generar representaciones gráficas (usando Matplotlib).
    """

    def mostrar_resultados_uniformes(self, u: np.ndarray, media: float, varianza: float):
        """Muestra las estadísticas y el histograma de la muestra Uniforme U(0,1)."""
        print("=" * 65)
        print("1. RESULTADOS DE LA DISTRIBUCIÓN UNIFORME U(0, 1)")
        print("=" * 65)
        print(f"Total de datos generados : {len(u)}")
        print(f"Media experimental       : {media:.4f} (Teórica: 0.5000)")
        print(f"Varianza experimental    : {varianza:.4f} (Teórica: 0.0833)\n")

        # Construcción del histograma de la variable uniforme
        plt.figure(figsize=(8, 4))
        plt.hist(u, bins=30, density=True, color='skyblue', edgecolor='black', alpha=0.7, label='Muestra U(0,1)')
        plt.axhline(1.0, color='red', linestyle='--', linewidth=2, label='Densidad Teórica f(u) = 1')
        plt.title('Distribución Uniforme U(0, 1) - N = 10,000')
        plt.xlabel('Valor de U')
        plt.ylabel('Densidad de Probabilidad')
        plt.legend()
        plt.grid(axis='y', alpha=0.3)
        plt.tight_layout()
        plt.show()

    def mostrar_muestra_exponencial(self, x: np.ndarray, lambd: float):
        """Muestra los primeros 10 valores generados y el total de datos de X."""
        print("=" * 65)
        print(f"2. TRANSFORMADA INVERSA - DISTRIBUCIÓN EXPONENCIAL (λ = {lambd})")
        print("=" * 65)
        print(f"Cantidad de datos generados: {len(x)}")
        print("Primeros 10 valores generados (X):")
        for i, valor in enumerate(x[:10], start=1):
            print(f"  X[{i:2d}] = {valor:.6f}")
        print()

    def graficar_comparacion_teorica(self, x: np.ndarray, x_teo: np.ndarray, y_teo: np.ndarray, lambd: float):
        """
        Algoritmo 3 (parte visual): Superpone el histograma de la muestra experimental X
        con la curva de densidad teórica f(x).
        """
        plt.figure(figsize=(8, 5))
        # density=True normaliza el histograma para que su área sume 1 y sea comparable con f(x)
        plt.hist(x, bins=50, density=True, color='lightgreen', edgecolor='black', alpha=0.65, label='Histograma Experimental (X)')
        plt.plot(x_teo, y_teo, color='darkred', linewidth=2.5, label=f'Densidad Teórica f(x) = {lambd}e^(-{lambd}x)')
        
        plt.title(f'Comparación Empírica vs Teórica (Distribución Exponencial λ = {lambd})')
        plt.xlabel('Variable Aleatoria X (Tiempo de espera)')
        plt.ylabel('Densidad de Probabilidad f(x)')
        plt.legend()
        plt.grid(alpha=0.3)
        plt.tight_layout()
        plt.show()

    def mostrar_tabla_estadisticas(self, lista_resultados: list):
        """
        Genera la tabla comparativa solicitada en la sección 6 de la guía
        utilizando un DataFrame de Pandas para una visualización limpia.
        """
        print("=" * 65)
        print("4. TABLA COMPARATIVA DE MEDIDAS ESTADÍSTICAS")
        print("=" * 65)
        
        df = pd.DataFrame(lista_resultados)
        # Renombramos las columnas para que coincidan con el formato de la guía
        df.columns = [
            'λ', 
            'Media Teórica', 
            'Media Exp.', 
            'Error Media (%)', 
            'Varianza Teórica', 
            'Varianza Exp.', 
            'Error Var. (%)'
        ]
        # Formateamos a 4 decimales para mayor precisión visual
        print(df.to_string(index=False, float_format=lambda val: f"{val:.4f}"))
        print()

    def graficar_comparacion_lambdas(self, datos_por_lambda: dict):
        """
        Algoritmo 5 (parte visual): Muestra en una sola gráfica cómo cambia la forma
        de la distribución exponencial al variar el parámetro lambda [0.5, 1.0, 2.0].
        """
        plt.figure(figsize=(9, 5))
        colores = ['#1f77b4', '#ff7f0e', '#2ca02c']
        
        for (lambd, x_muestra), color in zip(datos_por_lambda.items(), colores):
            plt.hist(
                x_muestra, 
                bins=60, 
                density=True, 
                histtype='step',       # 'step' dibuja solo el contorno para evitar que se tapen entre sí
                linewidth=2, 
                color=color, 
                label=f'λ = {lambd} (Media teo = {1/lambd:.2f})'
            )
            
        plt.title('Comparación de Distribuciones Exponenciales para diferentes valores de λ')
        plt.xlabel('Valor de X')
        plt.ylabel('Densidad de Probabilidad')
        plt.xlim(0, 8)  # Limitamos el eje X para apreciar mejor la concentración cerca de cero
        plt.legend()
        plt.grid(alpha=0.3)
        plt.tight_layout()
        plt.show()
