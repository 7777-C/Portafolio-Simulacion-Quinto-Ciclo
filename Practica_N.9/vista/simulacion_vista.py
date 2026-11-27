import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

class SimulacionVista:
    """
    Clase Vista: Encargada de presentar los resultados numéricos en consola mediante tablas
    de Pandas y generar las visualizaciones gráficas con Matplotlib.
    """

    def mostrar_tabla_resultados(self, lista_resultados: list, titulo: str):
        """
        Imprime la tabla comparativa de candidatos, aceptados, rechazados y eficiencia
        solicitada en la Sección 6 de la guía.
        """
        print("=" * 80)
        print(f" {titulo}")
        print("=" * 80)

        filas = []
        for res in lista_resultados:
            filas.append({
                "N° Candidatos (NG)": res["n_candidatos"],
                "Aceptados (NA)": res["aceptados"],
                "Rechazados": res["rechazados"],
                "Eficiencia Exp. (%)": res["eficiencia_exp"],
                "Eficiencia Teo. (%)": res["eficiencia_teo"],
                "Dif. Absoluta (%)": res["error_abs_%"]
            })

        df = pd.DataFrame(filas)
        print(df.to_string(index=False, float_format=lambda v: f"{v:.2f}"))
        print()

    def graficar_aceptados_rechazados(self, resultado: dict, x_teo: np.ndarray, y_teo: np.ndarray):
        """
        Objetivo 4: Visualiza gráficamente los puntos candidatos aceptados (bajo la curva f(x))
        y rechazados (entre f(x) y la envolvente M*g(x)), junto con la curva teórica.
        """
        n = resultado["n_candidatos"]
        m = resultado["m_constante"]
        tipo = resultado["tipo"]
        formula = "f(x) = 2x" if tipo == "lineal" else "f(x) = 3x²"

        plt.figure(figsize=(8, 5))

        # Puntos rechazados (en rojo, por encima de la curva objetivo)
        plt.scatter(
            resultado["x_rechazados"], 
            resultado["u_rechazados"], 
            color="crimson", 
            s=8, 
            alpha=0.45, 
            label=f"Rechazados ({resultado['rechazados']})"
        )

        # Puntos aceptados (en verde, por debajo de la curva objetivo)
        plt.scatter(
            resultado["x_aceptados"], 
            resultado["u_aceptados"], 
            color="seagreen", 
            s=8, 
            alpha=0.55, 
            label=f"Aceptados ({resultado['aceptados']})"
        )

        # Curva teórica f(x) y techo envolvente M * g(x) = M
        plt.plot(x_teo, y_teo, color="navy", linewidth=2.5, label=f"Densidad Objetivo {formula}")
        plt.axhline(m, color="black", linestyle="--", linewidth=1.5, label=f"Envolvente M·g(x) = {m}")

        plt.title(f"Método Aceptación-Rechazo ({formula}) | N = {n} | Eficiencia = {resultado['eficiencia_exp']:.2f}%")
        plt.xlabel("Variable candidata X ∈ [0, 1]")
        plt.ylabel("Altura escalada U · M · g(X)")
        plt.xlim(0, 1)
        plt.ylim(0, m + 0.2)
        plt.legend(loc="upper left")
        plt.grid(alpha=0.3)
        plt.tight_layout()
        plt.show()

    def graficar_histograma_y_curva(self, resultado: dict, x_teo: np.ndarray, y_teo: np.ndarray):
        """
        Sección 6: Muestra el histograma normalizado de las muestras aceptadas frente
        a la curva de densidad de probabilidad teórica f(x).
        """
        n = resultado["n_candidatos"]
        tipo = resultado["tipo"]
        formula = "f(x) = 2x" if tipo == "lineal" else "f(x) = 3x²"

        plt.figure(figsize=(8, 5))

        # density=True escala el histograma para que su área total sea 1, igual que f(x)
        plt.hist(
            resultado["x_aceptados"], 
            bins=30, 
            density=True, 
            color="cornflowerblue", 
            edgecolor="black", 
            alpha=0.7, 
            label=f"Histograma Muestras Aceptadas (n = {resultado['aceptados']})"
        )

        plt.plot(x_teo, y_teo, color="darkred", linewidth=2.5, label=f"Curva Teórica {formula}")

        plt.title(f"Ajuste de Distribución Empírica vs Teórica ({formula}) - N = {n}")
        plt.xlabel("Valor de la variable aleatoria X")
        plt.ylabel("Densidad de probabilidad f(x)")
        plt.xlim(0, 1)
        plt.legend(loc="upper left")
        plt.grid(alpha=0.3)
        plt.tight_layout()
        plt.show()
