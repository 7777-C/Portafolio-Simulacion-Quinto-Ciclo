#  Simulación: Método de la Transformada Inversa (Arquitectura MVC)

## 1. Descripción del proyecto
Este proyecto implementa computacionalmente el **Método de la Transformada Inversa** para la generación de variables aleatorias continuas (Uniformes y Exponenciales), desarrollado como parte de la **Práctica Nro. 08** de la asignatura de Simulación (Carrera de Computación - Universidad Nacional de Loja).

* **Propósito:** Simular muestras de $N = 10,000$ variables aleatorias a partir de números pseudoaleatorios uniformes $U(0,1)$ y validar su comportamiento estadístico frente a modelos matemáticos teóricos.
* **Problema resuelto:** Permite modelar tiempos de espera entre eventos independientes con tasas de ocurrencia variables ($\lambda$), automatizando el cálculo de errores porcentuales (media y varianza) y generando visualizaciones comparativas bajo una arquitectura limpia y desacoplada (**Modelo - Vista - Controlador**).

---

## 2. Tecnologías utilizadas
* **Lenguaje:** Python 3.14
* **Arquitectura:** Patrón de diseño Modelo - Vista - Controlador (MVC)
* **Librerías principales:**
  * `NumPy`: Generación vectorizada de números pseudoaleatorios y evaluación de funciones matemáticas ($F^{-1}(U) = -\frac{\ln(1-U)}{\lambda}$).
  * `Pandas`: Estructuración y formateo de tablas comparativas entre estadísticas experimentales y teóricas.
  * `Matplotlib`: Generación de histogramas empíricos y curvas de densidad de probabilidad teórica.
* **Entorno de desarrollo:** Visual Studio Code (VS Code).

---

## 3. Instalación
Sigue estos pasos para preparar el entorno en **Visual Studio Code**:

1. **Clonar o descargar el proyecto** y abrir la carpeta raíz (`Practica_N.8`) en VS Code (`Archivo > Abrir carpeta...`).
2. **Abrir la terminal integrada** (`Ctrl + ñ` en Windows/Linux o `Cmd + J` en macOS).
3. **Instalar las dependencias** necesarias ejecutando:
   ```bash
   pip install -r requirements.txt
   ```
   *(Si tienes múltiples versiones de Python instaladas en Windows, asegúrate de instalarlas en el intérprete activo)*:
   ```powershell
   python -m pip install numpy pandas matplotlib
   ```

---

## 4. Uso
Para iniciar la simulación completa, ejecuta el punto de entrada principal desde la terminal en la raíz del proyecto:

```bash
python main.py
```

### Flujo de ejecución esperado:
1. **Distribución Uniforme $U(0,1)$:** Imprime en consola la media y varianza de $10,000$ datos y despliega su histograma. *(Cierra la ventana del gráfico para continuar).*
2. **Transformada Inversa ($\lambda = 0.5$):** Muestra los primeros 10 valores generados de la variable exponencial $X$.
3. **Comparación Empírica vs. Teórica:** Despliega una gráfica superponiendo el histograma experimental con la curva teórica $f(x) = \lambda e^{-\lambda x}$. *(Cierra la ventana para continuar).*
4. **Análisis Multi-Tasa ($\lambda \in \{0.5, 1.0, 2.0\}$):** Imprime una tabla comparativa con los errores porcentuales de media y varianza, y muestra una gráfica final comparando las tres distribuciones.

---

## 5. Configuración
El proyecto funciona sin necesidad de variables de entorno externas. Sin embargo, puedes ajustar los parámetros de simulación directamente en los siguientes archivos si deseas realizar pruebas adicionales:
* **Tamaño de muestra ($N$) y semilla aleatoria:** Configurables en `modelo/simulacion_modelo.py` dentro del método `generar_uniformes(n=10000, semilla=42)`.
* **Tasas de ocurrencia ($\lambda$):** Configurables en `controlador/simulacion_controlador.py` dentro de la lista `tasas_lambda = [0.5, 1.0, 2.0]`.

---

## 6. Estructura del proyecto
El código está organizado bajo el patrón **MVC** para separar la lógica matemática de la presentación visual:

```text
Practica_N.8/
│
├── modelo/
│   ├── __init__.py               # Inicializador del paquete modelo
│   └── simulacion_modelo.py      # Lógica matemática: generación U(0,1), transformada inversa y cálculos estadísticos
│
├── vista/
│   ├── __init__.py               # Inicializador del paquete vista
│   └── simulacion_vista.py       # Interfaz de salida: impresión de tablas con Pandas y gráficos con Matplotlib
│
├── controlador/
│   ├── __init__.py               # Inicializador del paquete controlador
│   └── simulacion_controlador.py # Orquestador: conecta el Modelo con la Vista siguiendo los 5 algoritmos de la guía
│
├── main.py                       # Punto de entrada principal para ejecutar la aplicación
├── requirements.txt              # Lista de dependencias del proyecto
└── README.md                     # Documentación general del proyecto
```

---

## 7. Información adicional
* **Funcionalidades clave:**
  * Validación estricta de parámetros ($\lambda > 0$).
  * Uso de *Números Aleatorios Comunes* (reutilización del mismo vector $U$ para evaluar distintos valores de $\lambda$ y reducir varianza).
  * Normalización automática de histogramas (`density=True`) para comparación directa con funciones de densidad de probabilidad (PDF).
* **Contexto académico:**
  * **Institución:** Universidad Nacional de Loja (UNL) - FEIRNNR.
  * **Asignatura:** Simulación (5to Ciclo - Unidad 2).
  * **Docente:** Ing. José O. Guamán Q.
* **Licencia:** Uso educativo y académico.