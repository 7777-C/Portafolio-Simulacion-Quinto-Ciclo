# Generador Congruencial Lineal (LCG)

**Asignatura:** Simulación  
**Ciclo:** 5to  
**Práctica Nro.:** 05  
**Título:** Generación de números pseudoaleatorios mediante LCG  
**Autor:** Mark González  
**Docente:** Ing. José Guamán  
**Fecha:** [completar]

---

## 1. Descripción del proyecto

Aplicación de consola que implementa un **Generador Congruencial Lineal (LCG)** en **Java** y **Python**.

**Propósito:** generar, mostrar y analizar secuencias de números pseudoaleatorios.

**Problema que resuelve:** las simulaciones necesitan números aleatorios que se puedan reproducir. Con la misma semilla, este generador produce siempre la misma secuencia.

$$
X_{n+1} = (aX_n + c) \bmod m \qquad U_n = \frac{X_n}{m}
$$

---

## 2. Tecnologías utilizadas

| Tecnología | Uso |
| --- | --- |
| **Java** (JDK 11 o superior) | Versión con exportación a CSV |
| **Python 3** | Versión con gráfica |
| **Matplotlib** 3.5 o superior | Gráfica de la secuencia |
| **MVC** | Patrón de arquitectura |

No usa base de datos, servicios externos ni credenciales.

---

## 3. Instalación

Se necesita un JDK, Python 3 y pip. Desde la carpeta del proyecto:

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install "matplotlib>=3.5.0"
```

La versión Java no requiere dependencias externas.

---

## 4. Uso

### Java

```bash
cd lcg_project_java/src
javac -encoding UTF-8 ecu/edu/unl/lcg/Main.java
java ecu.edu.unl.lcg.Main
```

Muestra los primeros 20 valores y genera `datos_java.csv` con los 10000.

### Python

```bash
cd lcg_project_python
python main.py
```

Muestra los primeros 20 valores, guarda `grafica_lcg.png` y abre la gráfica con los primeros 200.

### Ejemplo de salida

| i | Xᵢ | Uᵢ |
| ---: | ---: | ---: |
| 1 | 87628868 | 0.02040269 |
| 2 | 71072467 | 0.01654785 |
| 3 | 2332836374 | 0.54315579 |

---

## 5. Configuración

| Parámetro | Valor | Descripción |
| --- | ---: | --- |
| `a` | 1664525 | Multiplicador |
| `c` | 1013904223 | Incremento |
| `m` | 4294967296 (2³²) | Módulo |
| `seed` | 12345 | Semilla inicial |
| Muestras | 10000 | Números generados |
| Vista previa | 20 | Filas mostradas en consola |

La semilla y las cantidades se cambian en `Main.java` o `main.py`; las constantes `a`, `c` y `m`, en `LcgModel.java` o `lcg_model.py`. No se requieren variables de entorno.

---

## 6. Estructura del proyecto

```text
Practica_N.5/
├── lcg_project_java/
│   └── src/
│       ├── ecu/edu/unl/lcg/
│       │   ├── controller/    # Coordina modelo y vista
│       │   ├── model/         # Lógica del LCG
│       │   ├── view/          # Tabla y exportación CSV
│       │   └── Main.java      # Punto de entrada
│       └── datos_java.csv
├── lcg_project_python/
│   ├── controllers/           # Coordina modelo y vista
│   ├── models/                # Lógica del LCG
│   ├── views/                 # Tabla y gráfica
│   ├── config.py              # Constantes de referencia
│   ├── main.py                # Punto de entrada
│   └── grafica_lcg.png
└── README.md
```

---

## 7. Información adicional

### Funcionalidades

* Generación y normalización de números pseudoaleatorios.
* Tabla en consola.
* Exportación a CSV (Java).
* Gráfica de la secuencia (Python).

### Capturas

![Secuencia generada por el LCG](lcg_project_python/grafica_lcg.png)

### API interna

El proyecto no expone una API web. Sus métodos principales son:

| Java | Python | Función |
| --- | --- | --- |
| `generateSequence` | `generate_sequence` | Genera los números |
| `reset` | `reset` | Reinicia la semilla |
| `printTable` | `print_table` | Muestra la tabla |
| `exportToCSV` | No aplica | Guarda el CSV |
| No aplica | `plot_sequence` | Genera la gráfica |

### Resultados

| Medida | Obtenido | Esperado |
| --- | ---: | ---: |
| Media | 0.4988 | 0.5000 |
| Varianza | 0.0830 | 0.0833 |
| Chi-cuadrado (10 intervalos) | 14.16 | menor que 16.92 |

Los enteros generados en Java y Python coinciden. Con un nivel de significancia de 0.05, la prueba de chi-cuadrado no rechaza la uniformidad.

### Contribuciones

1. Haz un fork del repositorio.
2. Crea una rama `feature/nombre-del-cambio`.
3. Envía un Pull Request a `main`.

### Licencia

Proyecto con fines académicos. No tiene una licencia de código abierto definida.

### Enlaces relacionados

* [Documentación de Python](https://docs.python.org/3/)
* [Documentación de Matplotlib](https://matplotlib.org/stable/)
* [Documentación de Java](https://docs.oracle.com/en/java/)

### Declaración de uso de Inteligencia Artificial

Se utilizó Inteligencia Artificial **únicamente para cosas puntuales**, como apoyo para aclarar dudas sobre el método, consultar sintaxis y ayuda en la redaccion en la documentación y el análisis de resultados. El trabajo fue revisado por mi persona.
