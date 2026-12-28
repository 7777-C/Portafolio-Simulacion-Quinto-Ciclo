# Simulación: Método de la Transformada Inversa

**Asignatura:** Simulación  
**Ciclo:** 5to  
**Carrera:** Computación, Universidad Nacional de Loja  
**Práctica Nro.:** 08  
**Título:** Generación de variables aleatorias mediante la Transformada Inversa  
**Autor:** Mark González  
**Docente:** Ing. José O. Guamán Q.  

---

## 1. Descripción del proyecto

Aplicación en **Python** que genera variables aleatorias uniformes y exponenciales, y las compara con sus modelos teóricos.

**Propósito:** generar 10000 números U(0,1) y transformarlos en una distribución exponencial.

**Problema que resuelve:** permite simular tiempos de espera entre eventos independientes con distintas tasas de ocurrencia (λ).

$$
X = -\frac{\ln(1-U)}{\lambda}
$$

---

## 2. Tecnologías utilizadas

| Tecnología | Uso |
| --- | --- |
| **Python 3** | Lenguaje principal |
| **NumPy** | Generación de números y cálculos |
| **Pandas** | Tabla comparativa |
| **Matplotlib** | Gráficas |
| **MVC** | Patrón de arquitectura |

No usa base de datos, servicios externos ni credenciales.

---

## 3. Instalación

Desde la carpeta del proyecto:

```bash
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

---

## 4. Uso

```bash
python main.py
```

El programa sigue este orden. Cierra cada gráfica para continuar.

1. Muestra la media, la varianza y el histograma de U(0,1).
2. Muestra los primeros 10 valores exponenciales con λ = 0.5.
3. Compara el histograma con la densidad teórica.
4. Muestra la tabla de errores para λ = 0.5, 1.0 y 2.0.
5. Grafica las tres distribuciones.

---

## 5. Configuración

| Parámetro | Valor | Dónde cambiarlo |
| --- | --- | --- |
| Tamaño de muestra | 10000 | `simulacion_controlador.py` |
| Semilla | 42 | `generar_uniformes` en `simulacion_modelo.py` |
| Tasa base | 0.5 | `lambda_base` en el controlador |
| Tasas comparadas | 0.5, 1.0, 2.0 | `tasas_lambda` en el controlador |

No se requieren variables de entorno.

---

## 6. Estructura del proyecto

```text
Practica_N.8/
├── modelo/
│   ├── __init__.py
│   └── simulacion_modelo.py       # Cálculos matemáticos y estadísticos
├── vista/
│   ├── __init__.py
│   └── simulacion_vista.py        # Consola y gráficas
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

* Generación de variables uniformes y exponenciales.
* Validación de que λ sea mayor que cero.
* Comparación entre valores experimentales y teóricos.
* Gráficas de las distribuciones.

### Capturas

![Distribución uniforme](capturas/uniforme.png)

![Comparación empírica y teórica](capturas/comparacion_teorica.png)

![Comparación de tasas](capturas/comparacion_lambdas.png)

### API interna

El proyecto no expone una API web. Sus métodos principales son:

| Método | Función |
| --- | --- |
| `generar_uniformes` | Genera la muestra U(0,1) |
| `aplicar_transformada_inversa` | Obtiene la muestra exponencial |
| `calcular_densidad_teorica` | Calcula la densidad teórica |
| `comparar_estadisticas` | Calcula media, varianza y errores |

### Resultados (semilla 42)

La muestra uniforme tiene una media de 0.4942 (teórica: 0.5000) y una varianza de 0.0827 (teórica: 0.0833).

| λ | Media teórica | Media experimental | Error media | Varianza teórica | Varianza experimental | Error varianza |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.5 | 2.0000 | 1.9550 | 2.25 % | 4.0000 | 3.7979 | 5.05 % |
| 1.0 | 1.0000 | 0.9775 | 2.25 % | 1.0000 | 0.9495 | 5.05 % |
| 2.0 | 0.5000 | 0.4887 | 2.25 % | 0.2500 | 0.2374 | 5.05 % |

### Interpretación

* Al aumentar λ, disminuyen la media y la varianza, y los valores se concentran cerca de cero.
* Los errores porcentuales son iguales para las tres tasas porque se reutiliza la misma muestra U, y λ solo cambia la escala de los valores.

### Contribuciones

1. Haz un fork del repositorio.
2. Crea una rama `feature/nombre-del-cambio`.
3. Envía un Pull Request a `main`.

### Licencia

Uso educativo y académico. No tiene una licencia de código abierto definida.

### Enlaces relacionados

* [Documentación de NumPy](https://numpy.org/doc/)
* [Documentación de Pandas](https://pandas.pydata.org/docs/)
* [Documentación de Matplotlib](https://matplotlib.org/stable/)

### Declaración de uso de Inteligencia Artificial

Se utilizó Inteligencia Artificial **únicamente para cosas puntuales**, como apoyo para aclarar dudas sobre la Transformada Inversa, consultar sintaxis y ayuda en la redaccion de la documentación. El trabajo fue revisado por mi persona.
