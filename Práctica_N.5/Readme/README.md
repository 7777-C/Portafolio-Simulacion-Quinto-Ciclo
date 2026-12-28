# Generador Congruencial Lineal (LCG)

**Asignatura:** Simulación  
**Ciclo:** 5to  
**Práctica Nro.:** 05  
**Título:** Generación de números pseudoaleatorios mediante LCG  
**Autor:** Mark González  
**Docente:** Ing. José Guamán  

---

## 1. Descripción

Este proyecto implementa un **Generador Congruencial Lineal (LCG)** en **Java** y **Python** para producir números pseudoaleatorios mediante la recurrencia:

$$
X_{n+1} = (aX_n + c) \bmod m
$$

Cada valor se normaliza al intervalo [0, 1):

$$
U_n = \frac{X_n}{m}
$$

---

## 2. Parámetros

| Parámetro | Valor | Descripción |
| --- | ---: | --- |
| `a` | 1664525 | Multiplicador |
| `c` | 1013904223 | Incremento |
| `m` | 4294967296 (2³²) | Módulo |
| `X₀` | 12345 | Semilla |
| `n` | 10000 | Cantidad de números generados |

Con estos parámetros el generador tiene **periodo completo** (2³²), porque cumple las condiciones de Hull-Dobell: `c` y `m` son coprimos, y `a − 1` es divisible para 4.

---

## 3. Arquitectura del proyecto

El proyecto se organiza con el patrón **Modelo - Vista - Controlador (MVC)**.

| Componente | Java | Python | Responsabilidad |
| --- | --- | --- | --- |
| **Modelo** | `LcgModel` | `LCGModel` | Genera y normaliza la secuencia. |
| **Vista** | `LcgView` | `LCGView` | Muestra la tabla; exporta CSV (Java) o grafica (Python). |
| **Controlador** | `LcgController` | `LCGController` | Coordina modelo y vista. |

En la versión Java, `Main` usa directamente el modelo y la vista.

---

## 4. Estructura del proyecto

```text
Practica_N.5/
├── lcg_project_java/
│   └── src/
│       ├── ecu/edu/unl/lcg/
│       │   ├── controller/LcgController.java
│       │   ├── model/LcgModel.java
│       │   ├── view/LcgView.java
│       │   └── Main.java
│       └── datos_java.csv
├── lcg_project_python/
│   ├── controllers/lcg_controller.py
│   ├── models/lcg_model.py
│   ├── views/lcg_view.py
│   ├── config.py
│   ├── main.py
│   └── grafica_lcg.png
└── Readme/
    ├── README.md
    └── requirements.txt
```

---

## 5. Tecnologías utilizadas

* **Java** (JDK 11 o superior)
* **Python 3**
* **Matplotlib** 3.5 o superior

---

## 6. Cómo ejecutar el proyecto

### 6.1 Java

```bash
cd lcg_project_java/src
javac -encoding UTF-8 ecu/edu/unl/lcg/Main.java
java ecu.edu.unl.lcg.Main
```

Muestra los primeros 20 valores y genera `datos_java.csv` con los 10000.

### 6.2 Python

```bash
cd lcg_project_python
pip install "matplotlib>=3.5.0"
python main.py
```

Muestra los primeros 20 valores y guarda `grafica_lcg.png` con los primeros 200.

---

## 7. Resultados

### Primeros valores

| i | Xᵢ | Uᵢ |
| ---: | ---: | ---: |
| 1 | 87628868 | 0.02040269 |
| 2 | 71072467 | 0.01654785 |
| 3 | 2332836374 | 0.54315579 |
| 4 | 2726892157 | 0.63490406 |
| 5 | 3908547000 | 0.91002951 |

Los 10000 valores enteros de Java y Python coinciden.

### Análisis estadístico (10000 valores)

| Medida | Obtenido | Esperado |
| --- | ---: | ---: |
| Media | 0.4988 | 0.5000 |
| Varianza | 0.0830 | 0.0833 |
| Chi-cuadrado (10 intervalos) | 14.16 | menor que 16.92 |

### Interpretación

La media y la varianza son cercanas a las de una distribución uniforme. La prueba de chi-cuadrado, con 9 grados de libertad y un nivel de significancia de 0.05, no rechaza la hipótesis de uniformidad. Esta prueba no evalúa por sí sola la independencia de los valores.

---

## 8. Declaración de uso de Inteligencia Artificial

Se utilizó Inteligencia Artificial **únicamente para cosas puntuales**, como apoyo de consulta:

* Aclarar dudas sobre el método congruencial lineal.
* Consultar detalles de sintaxis en Java y Python.
* Apoyar en la redacción de la documentación y el análisis de resultados.

La Inteligencia Artificial fue una herramienta de apoyo y no sustituyó el trabajo propio. El autor revisó el proyecto y comprende su funcionamiento.

---

## 9. Referencias

* Material de clase de la asignatura **Simulación**.
* Press, W. H. et al. *Numerical Recipes: The Art of Scientific Computing*.
* Matplotlib Development Team. *Matplotlib Documentation*.
