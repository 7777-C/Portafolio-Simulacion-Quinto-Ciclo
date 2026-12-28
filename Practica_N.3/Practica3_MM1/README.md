# Simulación de un Sistema de Colas M/M/1

**Asignatura:** Simulación  
**Ciclo:** 5to  
**Práctica Nro.:** 03  
**Título:** Simulación de un sistema de colas M/M/1  
**Autores:** Mark González, Richard, Santiago, Martina  
**Docente:** Ing. José Guamán  
**Fecha:** [completar]

---

## 1. Descripción

Aplicación de consola que calcula las métricas analíticas de un sistema de colas **M/M/1** y las compara con una **simulación de eventos discretos en SimPy**.

El modelo supone llegadas de Poisson (tasa **λ**), tiempos de servicio exponenciales (tasa **μ**), un solo servidor, cola de capacidad ilimitada y atención por orden de llegada (FIFO). El sistema es estable solo si **λ < μ**.

| Métrica | Significado | Fórmula |
| --- | --- | --- |
| `ρ` | Utilización del servidor | λ / μ |
| `L` | Clientes promedio en el sistema | λ / (μ − λ) |
| `Lq` | Clientes promedio en la cola | λ² / (μ (μ − λ)) |
| `W` | Tiempo promedio en el sistema | 1 / (μ − λ) |
| `Wq` | Tiempo promedio en la cola | λ / (μ (μ − λ)) |

### Escenarios

| Opción | Escenario | λ | μ | ρ |
| :---: | --- | ---: | ---: | ---: |
| 1 | Estable | 2.0 | 3.0 | 0.667 |
| 2 | Mayor utilización | 2.5 | 3.0 | 0.833 |
| 3 | Cerca de saturación | 2.9 | 3.0 | 0.967 |

---

## 2. Arquitectura del proyecto

### 2.1 Patrón MVC

| Componente | Responsabilidad |
| --- | --- |
| **Modelo** | Calcula las métricas teóricas y ejecuta la simulación. |
| **Vista** | Muestra el menú, la tabla comparativa y las gráficas. |
| **Controlador** | Recibe la opción del usuario y coordina el modelo y la vista. |

### 2.2 Patrón Factory

La clase `FactoryEscenarios` centraliza la creación de los escenarios: recibe la opción del menú y devuelve sus parámetros (`nombre`, `lambd`, `mu`), o `None` si la opción no existe. Así el controlador no necesita conocer los valores de cada escenario.

---

## 3. Estructura del proyecto

```text
Practica3_MM1/
├── Controller/
│   ├── __init__.py
│   ├── controlador_mm1.py
│   └── factory_escenarios.py
├── Model/
│   ├── __init__.py
│   ├── simulacion_mm1.py
│   └── teoria_mm1.py
├── View/
│   ├── __init__.py
│   └── vista_mm1.py
├── main.py
├── requirements.txt
├── graficas_mm1.png
└── README.md
```

---

## 4. Funcionamiento de la simulación

```text
Selección del escenario
          │
          ▼
Validación de estabilidad (λ < μ)
          │
          ▼
Cálculo de métricas teóricas
          │
          ▼
Simulación con SimPy (3 réplicas)
          │
          ▼
Tabla Teórico vs. Simulado
          │
          ▼
Gráficas
```

| Parámetro | Valor | Propósito |
| --- | ---: | --- |
| `tiempo_total` | 50000 | Duración de cada réplica, en unidades de tiempo. |
| `calentamiento` | 5000 | Periodo inicial que se descarta. |
| `repeticiones` | 3 | Réplicas independientes que se promedian. |
| `semilla` | 42 | Permite repetir los resultados (se usan 42, 43 y 44). |

Las réplicas se ejecutan en paralelo y, si eso falla, una después de otra. `L`, `Lq` y `ρ` se promedian ponderando por tiempo, a partir de muestras periódicas; `W` y `Wq` se promedian por cliente.

---

## 5. Tecnologías utilizadas

* **Python 3.12 o superior** (lo exige NumPy 2.5.4)
* **SimPy 4.1.2**
* **NumPy 2.5.4**
* **Matplotlib 3.11.2**
* Patrones **MVC** y **Factory**

---

## 6. Cómo ejecutar el proyecto

```bash
git clone https://github.com/RichardC022/Practica3_MM1.git
cd Practica3_MM1
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

En Ubuntu o Debian puede ser necesario instalar antes el módulo de entornos virtuales:

```bash
sudo apt install python3-venv
```

En el menú se elige un escenario (`1`, `2` o `3`) o se sale con `0`.

---

## 7. Salida esperada

El programa muestra en consola la tabla comparativa y genera `graficas_mm1.png` con dos gráficas de la primera réplica: la evolución del tamaño de la cola y el tiempo de espera de cada cliente.

![Gráficas de la simulación](graficas_mm1.png)

---

## 8. Resultados

| Escenario | Métrica | Teórico | Simulado | Error |
| --- | --- | ---: | ---: | ---: |
| Estable | ρ | 0.6667 | 0.6648 | −0.3 % |
| | L | 2.0000 | 1.9849 | −0.8 % |
| | Lq | 1.3333 | 1.3201 | −1.0 % |
| | W | 1.0000 | 0.9936 | −0.6 % |
| | Wq | 0.6667 | 0.6609 | −0.9 % |
| Mayor utilización | ρ | 0.8333 | 0.8328 | −0.1 % |
| | L | 5.0000 | 5.0043 | +0.1 % |
| | Lq | 4.1667 | 4.1714 | +0.1 % |
| | W | 2.0000 | 1.9989 | −0.1 % |
| | Wq | 1.6667 | 1.6659 | −0.0 % |
| Cerca de saturación | ρ | 0.9667 | 0.9653 | −0.1 % |
| | L | 29.0000 | 27.3479 | −5.7 % |
| | Lq | 28.0333 | 26.3826 | −5.9 % |
| | W | 10.0000 | 9.4334 | −5.7 % |
| | Wq | 9.6667 | 9.1004 | −5.9 % |

### Interpretación

* En los dos primeros escenarios, la simulación difiere de la teoría en 1 % o menos.
* Al acercarse λ a μ, la cola crece de forma no lineal: pasar de λ = 2.0 a λ = 2.9 multiplica `Lq` teórico de 1.33 a 28.03.
* Cerca de la saturación el error llega a casi 6 %, porque la variabilidad es mucho mayor y se necesitan simulaciones más largas o más réplicas para estimar bien los promedios.

---

## 9. Declaración de uso de Inteligencia Artificial

Se emplearon herramientas de inteligencia artificial generativa como apoyo para la revisión de código, depuración de errores sintácticos y optimización de documentación. Todo el diseño, lógica del sistema, validación de resultados y decisiones finales fueron realizados de manera autónoma e independiente por los autores.

### 9.1 Explicación de conceptos

* **Richard (modelo teórico):** "Explícame las fórmulas del modelo M/M/1 y cómo se calculan L, Lq, W y Wq."
* **Santiago (simulación):** "Dame un ejemplo básico de simulación M/M/1 con SimPy usando simpy.Resource."
* **Mark (patrón de diseño):** "Explícame el patrón Factory Method con un ejemplo simple en Python y cómo aplicarlo en MVC."

### 9.2 Solución de errores

* **Santiago (SimPy):** "Me sale este error en SimPy: 'TypeError: 'generator' object is not callable'. ¿Cómo lo soluciono?"
* **Martina (Matplotlib):** "Mi gráfica de matplotlib no se muestra, solo sale el mensaje 'Figure size 640x480 with 0 Axes'. ¿Qué está mal?"
* **Mark (importaciones):** "Me sale 'ModuleNotFoundError: No module named controller'. Estoy corriendo main.py desde la raíz del proyecto. ¿Cómo lo arreglo?"
* **Mark (controlador):** "Mi bucle while en el controlador no termina cuando el usuario elige 0. ¿Por qué pasa?"

### 9.3 Sintaxis de librerías

* **Santiago (SimPy):** "¿Cuál es la diferencia entre simpy.Resource y simpy.Store en SimPy?"
* **Martina (Matplotlib):** "Cómo graficar una lista de números con matplotlib y cómo formatear una tabla en consola en Python."
* **Martina (formato de tablas):** "Cómo usar '{:<20}'.format() para alinear texto a la izquierda en Python."

---

## 10. Referencias

* Material de clase de la asignatura **Simulación**.
* SimPy. *Documentation*.
* NumPy Developers. *NumPy Documentation*.
* Matplotlib Development Team. *Matplotlib Documentation*.
