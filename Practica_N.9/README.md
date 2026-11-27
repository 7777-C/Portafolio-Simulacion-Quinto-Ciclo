# 📊 Simulación: Método de Aceptación-Rechazo de Von Neumann (MVC)

## 1. Descripción del proyecto
Este proyecto implementa computacionalmente el **método de Aceptación-Rechazo de Von Neumann** para generar variables aleatorias continuas que siguen una distribución de probabilidad objetivo $f(x)$ a partir de una distribución propuesta $g(x)$, estructurado bajo el patrón arquitectónico **Modelo - Vista - Controlador (MVC)**.

* **Propósito:** Simular muestras aleatorias con distintos tamaños de candidatos ($N \in \{1000, 5000, 10000\}$), clasificar candidatos aceptados y rechazados, y evaluar la eficiencia experimental frente a la eficiencia teórica $ET = \frac{1}{M} \times 100\%$.
* **Problema resuelto:** Permite generar variables aleatorias de distribuciones cuya función acumulada inversa es compleja o se desea analizar geométricamente mediante envolventes, cubriendo tanto la función principal $f(x) = 2x$ ($M=2$) como la actividad complementaria $f(x) = 3x^2$ ($M=3$) en el dominio $[0, 1]$.

---

## 2. Tecnologías utilizadas
El sistema fue desarrollado utilizando el ecosistema científico de Python:

* **Lenguaje:** Python 3.x
* **Cálculo numérico y vectorización:** `NumPy`
* **Distribuciones estadísticas:** `SciPy` (`scipy.stats`)
* **Tabulación de resultados:** `Pandas`
* **Visualización gráfica (dispersión e histogramas):** `Matplotlib`
* **Entorno de desarrollo:** Visual Studio Code (VS Code)

---

## 3. Instalación
Sigue estos pasos para preparar el entorno de trabajo en tu computadora:

1. Extrae la carpeta del proyecto y ábrela en **Visual Studio Code** (`Archivo > Abrir carpeta...`).
2. Abre la terminal integrada (`Ctrl + ñ` o `Terminal > Nueva terminal`).
3. Instala las dependencias necesarias ejecutando:
   ```bash
   pip install -r requirements.txt
   ```
   *(En Windows, si tienes varias versiones de Python instaladas, usa `python -m pip install -r requirements.txt`).*

---

## 4. Configuración
El proyecto funciona de manera autónoma sin requerir bases de datos ni claves externas. Si deseas personalizar la simulación, puedes modificar los siguientes parámetros:

* **Tamaños de muestra ($N$):** Configurables en la lista `tamanos_candidatos = [1000, 5000, 10000]` dentro de `controlador/simulacion_controlador.py`.
* **Semilla pseudoaleatoria:** Configurable en el parámetro `semilla=42` dentro de `modelo/simulacion_modelo.py` para variar las secuencias aleatorias.

---

## 5. Uso
Para ejecutar la simulación completa desde la terminal de VS Code, corre el archivo principal:

```bash
python main.py
```

**Flujo de ejecución:**
1. Imprime en consola la tabla comparativa para **$f(x) = 2x$** ($N = 1000, 5000, 10000$) comparando la eficiencia experimental con la teórica ($50\%$).
2. Despliega la gráfica de dispersión de **puntos aceptados vs. rechazados** y el **histograma superpuesto con la curva teórica** para $N = 10,000$. *(Cierra cada ventana gráfica para avanzar al siguiente paso).*
3. Ejecuta automáticamente la **actividad complementaria** para **$f(x) = 3x^2$** ($M = 3$, eficiencia teórica $33.33\%$), mostrando su tabla estadística y sus respectivas gráficas.

---

## 6. Estructura del proyecto
El código está organizado siguiendo la separación de responsabilidades del patrón **MVC**:

```text
practica09_aceptacion_rechazo/
│
├── modelo/
│   ├── __init__.py               # Inicializador del paquete Modelo
│   └── simulacion_modelo.py      # Lógica matemática: algoritmo de Von Neumann, f(x), g(x), R y eficiencias
│
├── vista/
│   ├── __init__.py               # Inicializador del paquete Vista
│   └── simulacion_vista.py       # Salida visual: tablas en Pandas, gráficos de dispersión e histogramas
│
├── controlador/
│   ├── __init__.py               # Inicializador del paquete Controlador
│   └── simulacion_controlador.py # Orquestador: ejecuta los escenarios N=1000, 5000, 10000 y conecta Modelo-Vista
│
├── main.py                       # Punto de entrada principal para ejecutar la aplicación
├── requirements.txt              # Dependencias del proyecto (numpy, scipy, matplotlib, pandas)
└── README.md                     # Documentación técnica del proyecto
```

---

## 7. Información adicional
* **Contexto académico:** Práctica Nro. 09 — Asignatura de *Simulación* (Unidad 2: Generación de números pseudoaleatorios y generación de variables aleatorias), Carrera de Computación — Universidad Nacional de Loja (UNL).
* **Fundamento geométrico:** La constante $M = \max(f(x)/g(x))$ define el techo del rectángulo envolvente $[0, 1] \times [0, M]$. Mientras mayor sea $M$ (como al pasar de $M=2$ a $M=3$), mayor es el área de rechazo entre $M \cdot g(x)$ y $f(x)$, reduciendo la eficiencia del algoritmo del $50\%$ al $33.33\%$.
