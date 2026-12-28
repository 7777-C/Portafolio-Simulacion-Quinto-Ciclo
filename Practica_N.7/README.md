# Estimación de π con el Método de Monte Carlo

**Asignatura:** Simulación  
**Ciclo:** 5to  
**Carrera:** Computación, Universidad Nacional de Loja  
**Práctica Nro.:** 07  
**Título:** Estimación de π con el método de Monte Carlo  
**Unidad 2:** Generación de números pseudoaleatorios y variables aleatorias  
**Autor:** Mark González  
**Docente:** Ing. José O. Guamán Q.  

---

## 1. Descripción del proyecto

Aplicación de consola en **Python** y **Java** que estima π mediante experimentos aleatorios.

**Propósito:** aproximar el valor de π y analizar cómo influye el tamaño de la muestra en el error.

**Problema que resuelve:** muestra cómo calcular un valor por muestreo aleatorio. Se generan N puntos en el cuadrado [−1, 1] × [−1, 1] y se cuentan los que cumplen x² + y² ≤ 1:

$$
\pi \approx 4 \cdot \frac{N_c}{N}
$$

`Nc` es la cantidad de puntos dentro del círculo y `N` el total.

---

## 2. Tecnologías utilizadas

| Tecnología | Uso |
| --- | --- |
| **Python 3.7 o superior** | Implementación en Python |
| **Matplotlib** | Gráficas (opcional) |
| **Java (JDK 17 o superior)** | Implementación en Java |
| **LCG de 48 bits** | Generación de números pseudoaleatorios |
| **CSV** | Exportación de resultados |
| **MVC** | Patrón de arquitectura |

No usa base de datos, servicios externos ni credenciales.

---

## 3. Instalación

Verifica que tengas Python y el JDK:

```bash
python --version
javac -version
```

Para generar las gráficas, instala Matplotlib:

```bash
pip install matplotlib
```

La versión Java no requiere dependencias externas.

---

## 4. Uso

Los comandos parten de la carpeta principal del proyecto.

### Python

```bash
cd python
python main.py          # semilla 42
python main.py 123      # otra semilla
cd ..
```

### Java en Linux o macOS

```bash
cd java
mkdir -p out
javac -encoding UTF-8 -d out $(find src -name "*.java")
java -cp out Main 42 ../resultados
cd ..
```

### Java en Windows (PowerShell)

```powershell
cd java
mkdir out
javac -encoding UTF-8 -d out (Get-ChildItem -Recurse src -Filter *.java).FullName
java -cp out Main 42 ..\resultados
cd ..
```

### Comparar resultados

```bash
python comparar_resultados.py
```

Genera `resultados/tabla_comparativa.csv` y verifica que Python y Java obtengan los mismos resultados numéricos.

---

## 5. Configuración

| Parámetro | Valor | Dónde cambiarlo |
| --- | --- | --- |
| Semilla | 42 | Primer argumento al ejecutar |
| Tamaños de muestra | 1000, 10000, 100000 y 1000000 | `TAMANOS` en `main.py` y `Main.java` |
| Carpeta de salida en Java | `resultados` | Segundo argumento al ejecutar |

Para comparar, se debe usar la misma semilla en ambos lenguajes. No se requieren variables de entorno.

---

## 6. Estructura del proyecto

```text
Practica_N.7/
├── python/
│   ├── model/                  # Generador y cálculo de π
│   ├── view/                   # Consola, CSV y gráficas
│   ├── controller/             # Coordina y mide tiempos
│   └── main.py                 # Punto de entrada
├── java/
│   └── src/
│       ├── model/              # Generador y cálculo de π
│       ├── view/               # Consola y CSV
│       ├── controller/         # Coordina y mide tiempos
│       └── Main.java           # Punto de entrada
├── resultados/                 # CSV y gráficas
├── comparar_resultados.py      # Comparación Python y Java
└── README.md
```

---

## 7. Información adicional

### Funcionalidades

* Estimación de π con cuatro tamaños de muestra.
* Registro de error absoluto y tiempo de ejecución.
* Exportación a CSV y comparación entre lenguajes.
* Gráficas de los puntos y del error.

### Capturas

![Puntos dentro y fuera del círculo](resultados/puntos_montecarlo.png)

![Error frente al tamaño de muestra](resultados/error_vs_n.png)

### API interna

El proyecto no expone una API web. Sus métodos principales son:

| Python | Java | Función |
| --- | --- | --- |
| `next_double` | `nextDouble` | Genera un número en [0, 1) |
| `contar_puntos_dentro` | `contarPuntosDentro` | Cuenta los puntos del círculo |
| `estimar_pi` | `estimarPi` | Calcula la estimación |
| `error_absoluto` | `errorAbsoluto` | Calcula el error |

### Resultados (semilla 42)

| N | π estimado | Error absoluto | Tiempo Python (ms) | Tiempo Java (ms) |
| ---: | ---: | ---: | ---: | ---: |
| 1000 | 3.312000 | 0.170407 | 3.154 | 7.138 |
| 10000 | 3.137200 | 0.004393 | 101.680 | 6.720 |
| 100000 | 3.142040 | 0.000447 | 538.131 | 26.191 |
| 1000000 | 3.143472 | 0.001879 | 3214.646 | 96.250 |

### Interpretación

* Python y Java obtienen el mismo π estimado porque usan el mismo generador y la misma semilla.
* El error tiende a disminuir al aumentar N, pero no siempre: fue mayor con 1000000 puntos que con 100000.
* En la ejecución registrada, Java fue más lento con 1000 puntos y más rápido en los demás tamaños.
* Los tiempos dependen del equipo y cambian entre ejecuciones.

### Contribuciones

1. Haz un fork del repositorio.
2. Crea una rama `feature/nombre-del-cambio`.
3. Envía un Pull Request a `main`.

### Licencia

Proyecto académico de uso educativo. No tiene una licencia de código abierto definida.

### Enlaces relacionados

* [Documentación de Python](https://docs.python.org/3/)
* [Documentación de Matplotlib](https://matplotlib.org/stable/)
* [Documentación de Java](https://docs.oracle.com/en/java/)

### Declaración de uso de Inteligencia Artificial

Se utilizó Inteligencia Artificial **únicamente para cosas puntuales**, como apoyo para aclarar dudas sobre el método de Monte Carlo, consultar sintaxis y ayuda en la redaccion de la documentación. El trabajo fue revisado por mi persona.
