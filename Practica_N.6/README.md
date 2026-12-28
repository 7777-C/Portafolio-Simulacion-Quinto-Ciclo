# Validación Estadística de Números Pseudoaleatorios

**Asignatura:** Simulación  
**Ciclo:** 5to  
**Práctica Nro.:** 06  
**Título:** Validación estadística de números pseudoaleatorios (LCG, Chi-cuadrado y KS)  
**Autor:** Mark González  
**Docente:** Ing. José Guamán  
**Fecha:** [completar]

---

## 1. Descripción del proyecto

Aplicación de consola en **Python** y **Java** que genera números con un **Generador Congruencial Lineal (LCG)** y los evalúa con pruebas estadísticas.

**Propósito:** comprobar si los números generados son compatibles con una distribución uniforme U(0,1).

**Problema que resuelve:** permite detectar generadores inadecuados antes de usarlos en una simulación.

$$
X_{n+1} = (aX_n + c) \bmod m \qquad U_{n+1} = \frac{X_{n+1}}{m}
$$

---

## 2. Tecnologías utilizadas

| Tecnología | Uso |
| --- | --- |
| **Python 3.9 o superior** | Implementación en Python |
| **Matplotlib** | Gráficas en Python |
| **Java (JDK 17 o superior)** | Implementación en Java |
| **Java2D** | Gráficas en Java |
| **CSV** | Exportación de resultados |
| **MVC** | Patrón de arquitectura |

No usa base de datos, servicios externos ni credenciales.

---

## 3. Instalación

Desde la carpeta del proyecto:

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install matplotlib
```

La versión Java no requiere dependencias externas.

---

## 4. Uso

### Python

```bash
cd python
python main.py
```

### Java

```bash
cd java
mkdir out
javac -encoding UTF-8 -d out src/Main.java src/modelo/*.java src/vista/*.java src/controlador/*.java
java -cp out Main
```

### Comparar Python y Java

Después de ejecutar ambas versiones, desde la carpeta del proyecto:

```bash
cd python
python comparar.py
```

---

## 5. Configuración

| Nombre | Semilla | a | c | m |
| --- | ---: | ---: | ---: | ---: |
| NumRecipes (principal) | 12345 | 1664525 | 1013904223 | 2³² |
| ANSI_C | 12345 | 1103515245 | 12345 | 2³¹ |
| RANDU | 1 | 65539 | 0 | 2³¹ |
| PeriodoCorto | 7 | 1229 | 1 | 2048 |
| Degenerado | 1 | 2 | 0 | 2³¹ |

| Parámetro | Valor |
| --- | --- |
| Números por prueba | 10000 |
| Intervalos de Chi-cuadrado | 10 |
| Nivel de significancia | 0.05 |
| Puntos para estimar π | 1000, 10000, 100000 y 1000000 |

Los generadores se configuran en `controlador.py` y `Controlador.java`. No se requieren variables de entorno.

---

## 6. Estructura del proyecto

```text
Practica_N.6/
├── python/
│   ├── modelo/          # LCG, pruebas y Monte Carlo
│   ├── vista/           # Consola y gráficas
│   ├── controlador/     # Coordinación
│   ├── salida/          # Gráficas y CSV
│   ├── comparar.py      # Comparación con Java
│   └── main.py          # Punto de entrada
├── java/
│   ├── src/
│   │   ├── modelo/      # LCG, pruebas y Monte Carlo
│   │   ├── vista/       # Consola y gráficas
│   │   ├── controlador/ # Coordinación
│   │   └── Main.java    # Punto de entrada
│   └── salida/          # Gráficas y CSV
└── README.md
```

---

## 7. Información adicional

### Funcionalidades

* Generación de números pseudoaleatorios.
* Pruebas de Chi-cuadrado y Kolmogorov-Smirnov.
* Comparación de cinco configuraciones.
* Estimación de π por Monte Carlo.
* Exportación de gráficas y CSV.

### Capturas

![Histograma y distribución acumulada](python/salida/python_NumRecipes.png)

![Generador degenerado](python/salida/python_Degenerado.png)

### API interna

El proyecto no expone una API web. Sus funciones principales son:

| Python | Java | Función |
| --- | --- | --- |
| `generar` | `generar` | Genera la secuencia |
| `prueba_chi_cuadrado` | `chiCuadrado` | Prueba Chi-cuadrado |
| `prueba_ks` | `kolmogorovSmirnov` | Prueba KS |
| `estimar_pi` | `estimar` | Estima π |

### Resultados de las pruebas

| Generador | Chi² | p (Chi²) | D (KS) | p (KS) | Decisión |
| --- | ---: | ---: | ---: | ---: | --- |
| NumRecipes | 14.160 | 0.11675 | 0.00596 | 0.86857 | No se rechaza H0 |
| ANSI_C | 6.642 | 0.67434 | 0.00809 | 0.52805 | No se rechaza H0 |
| RANDU | 8.812 | 0.45481 | 0.00636 | 0.81267 | No se rechaza H0 |
| PeriodoCorto | 0.262 | 1.00000 | 0.00206 | 1.00000 | No se rechaza H0 |
| Degenerado | 89940.012 | 0.00000 | 0.99868 | 0.00000 | Se rechaza H0 |

### Estimación de π

| N | π estimado | Error | Tiempo Python (s) | Tiempo Java (s) |
| ---: | ---: | ---: | ---: | ---: |
| 1000 | 3.172000 | 0.030407 | 0.0007 | 0.0000 |
| 10000 | 3.158800 | 0.017207 | 0.0071 | 0.0002 |
| 100000 | 3.141080 | 0.000513 | 0.2854 | 0.0040 |
| 1000000 | 3.142656 | 0.001063 | 1.5402 | 0.0183 |

### Interpretación

* Solo el generador degenerado es rechazado por las pruebas.
* Superar las pruebas de uniformidad **no garantiza que un generador sea bueno**. RANDU tiene una fuerte correlación entre valores consecutivos y PeriodoCorto repite su secuencia cada 2048 números.
* Python y Java obtienen las mismas estimaciones de π. En las ejecuciones guardadas, Java fue más rápido.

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

Se utilizó Inteligencia Artificial **únicamente para cosas puntuales**, como apoyo para aclarar dudas sobre las pruebas estadísticas, consultar sintaxis y ayuda en la redaccion de la documentación y la interpretación de resultados. El trabajo fue revisado por el autor, quien comprende su funcionamiento.
