# Simulación: Método de Aceptación-Rechazo de Von Neumann

**Asignatura:** Simulación  
**Ciclo:** 5to  
**Carrera:** Computación, Universidad Nacional de Loja  
**Práctica Nro.:** 09  
**Título:** Generación de variables aleatorias mediante Aceptación-Rechazo  
**Autor:** Mark González  
**Docente:** Ing. José O. Guamán Q.  

---

## 1. Descripción del proyecto

Aplicación en **Python** que genera variables aleatorias continuas con el método de **Aceptación-Rechazo**.

**Propósito:** simular las densidades f(x) = 2x y f(x) = 3x² en el intervalo [0, 1], y comparar la eficiencia experimental con la teórica.

**Problema que resuelve:** permite generar muestras de una distribución objetivo a partir de una distribución propuesta más sencilla, g(x) = 1.

Un candidato X se acepta cuando:

$$
U \le \frac{f(X)}{M \cdot g(X)}
$$

La eficiencia teórica es `1 / M × 100 %`.

---

## 2. Tecnologías utilizadas

| Tecnología | Uso |
| --- | --- |
| **Python 3** | Lenguaje principal |
| **NumPy** | Cálculo numérico |
| **SciPy** | Generación de muestras uniformes |
| **Pandas** | Tablas de resultados |
| **Matplotlib** | Gráficas |
| **MVC** | Patrón de arquitectura |

No usa base de datos, servicios externos ni credenciales.

---

## 3. Instalación

Desde la carpeta del proyecto:

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

---

## 4. Uso

```bash
python main.py
```

El programa sigue este orden. Cierra cada gráfica para continuar.

1. Muestra la tabla de resultados para f(x) = 2x.
2. Grafica los puntos aceptados y rechazados.
3. Grafica el histograma junto a la curva teórica.
4. Repite la tabla y las gráficas para f(x) = 3x².

---

## 5. Configuración

| Parámetro | Valor | Dónde cambiarlo |
| --- | --- | --- |
| Candidatos | 1000, 5000, 10000 | `tamanos_candidatos` en el controlador |
| Semilla | 42 | Llamadas del controlador (`semilla=42`) |
| M para 2x | 2 | `simulacion_modelo.py` |
| M para 3x² | 3 | `simulacion_modelo.py` |

No se requieren variables de entorno.

---

## 6. Estructura del proyecto

```text
Practica_N.9/
├── modelo/
│   ├── __init__.py
│   └── simulacion_modelo.py       # Algoritmo y eficiencias
├── vista/
│   ├── __init__.py
│   └── simulacion_vista.py        # Tablas y gráficas
├── controlador/
│   ├── __init__.py
│   └── simulacion_controlador.py  # Coordina modelo y vista
├── main.py                        # Punto de entrada
├── requirements.txt               # Dependencias
└── README.md
```

---

## 7. Información adicional

### Funcionalidades

* Generación y clasificación de candidatos.
* Cálculo de la eficiencia experimental.
* Comparación con la eficiencia teórica.
* Gráficas de dispersión e histogramas.

### Capturas

![Puntos aceptados y rechazados para 2x](capturas/dispersion_2x.png)

![Histograma para 2x](capturas/histograma_2x.png)

![Puntos aceptados y rechazados para 3x²](capturas/dispersion_3x2.png)

![Histograma para 3x²](capturas/histograma_3x2.png)

### API interna

El proyecto no expone una API web. Sus métodos principales son:

| Método | Función |
| --- | --- |
| `ejecutar_aceptacion_rechazo` | Ejecuta el algoritmo |
| `calcular_curva_teorica` | Genera los puntos de f(x) |
| `mostrar_tabla_resultados` | Muestra la tabla |
| `graficar_aceptados_rechazados` | Grafica los candidatos |
| `graficar_histograma_y_curva` | Compara la muestra con f(x) |

### Resultados (semilla 42)

| f(x) | Candidatos | Aceptados | Rechazados | Eficiencia experimental | Eficiencia teórica | Diferencia |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2x | 1000 | 500 | 500 | 50.00 % | 50.00 % | 0.00 |
| 2x | 5000 | 2505 | 2495 | 50.10 % | 50.00 % | 0.10 |
| 2x | 10000 | 4909 | 5091 | 49.09 % | 50.00 % | 0.91 |
| 3x² | 1000 | 323 | 677 | 32.30 % | 33.33 % | 1.03 |
| 3x² | 5000 | 1688 | 3312 | 33.76 % | 33.33 % | 0.43 |
| 3x² | 10000 | 3256 | 6744 | 32.56 % | 33.33 % | 0.77 |

La diferencia se expresa en puntos porcentuales.

### Interpretación

* Las eficiencias experimentales están cerca de las teóricas.
* Al pasar de M = 2 a M = 3 aumenta la proporción de rechazos.
* Una muestra mayor no garantiza una diferencia menor en una ejecución particular.

### Contribuciones

1. Haz un fork del repositorio.
2. Crea una rama `feature/nombre-del-cambio`.
3. Envía un Pull Request a `main`.

### Licencia

Uso educativo y académico. No tiene una licencia de código abierto definida.

### Enlaces relacionados

* [Documentación de NumPy](https://numpy.org/doc/)
* [Documentación de SciPy](https://docs.scipy.org/doc/scipy/)
* [Documentación de Pandas](https://pandas.pydata.org/docs/)
* [Documentación de Matplotlib](https://matplotlib.org/stable/)

### Declaración de uso de Inteligencia Artificial

Se utilizó Inteligencia Artificial **únicamente para cosas puntuales**, como apoyo para aclarar dudas sobre el método de Aceptación-Rechazo, consultar sintaxis y ayuda en la redaccion en la documentación. El trabajo fue revisado por mi persona.
