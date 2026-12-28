# Simulación del Modelo Epidemiológico SIR

**Asignatura:** Simulación  
**Ciclo:** 5to  
**Práctica Nro.:** 04  
**Título:** Simulación estocástica del modelo epidemiológico SIR  
**Autor:** Mark González  
**Docente:** Ing. José Guamán

---

## 1. Descripción

Aplicación de consola en **Java** que simula la propagación de una enfermedad en una población mediante el modelo **SIR**. Cada persona se representa como un individuo que puede estar en uno de tres estados:

| Estado | Significado |
| --- | --- |
| **S** (Susceptible) | Puede contagiarse. |
| **I** (Infectado) | Puede contagiar a otros. |
| **R** (Recuperado) | Tiene inmunidad permanente. |

La simulación es **estocástica** y avanza en pasos discretos. Al final exporta los resultados a un archivo CSV.

---

## 2. Parámetros de la simulación

| Parámetro | Valor | Descripción |
| --- | ---: | --- |
| `poblacionTotal` | 100 | Número de individuos. |
| `infectadosIniciales` | 20 | Infectados en el paso 0. |
| `beta` | 0.50 | Probabilidad de contagio por cada par infectado-susceptible y por paso. |
| `gamma` | 0.10 | Probabilidad de que un infectado se recupere en cada paso. |
| `pasosSimulacion` | 100 | Número de pasos simulados. |

Los parámetros se configuran en `Main.java`.

---

## 3. Funcionamiento del modelo

En cada paso:

1. Se identifican los susceptibles e infectados que hay al inicio del paso.
2. Cada infectado intenta contagiar a cada susceptible con probabilidad `beta`.
3. Cada individuo que ya estaba infectado se recupera con probabilidad `gamma`.
4. Se cuentan los individuos en cada estado.

Quien se contagia en un paso no puede contagiar ni recuperarse hasta el siguiente. La población se mantiene constante:

```text
S + I + R = 100
```

Como cada susceptible se expone a todos los infectados, su probabilidad de contagiarse en un paso es:

```text
P(contagio) = 1 - (1 - beta)^I
```

---

## 4. Arquitectura del proyecto

Se aplica el patrón **Modelo - Vista - Controlador (MVC)**.

| Componente | Clases | Responsabilidad |
| --- | --- | --- |
| **Modelo** | `ModeloSIR`, `Individuo`, `Estado`, `Resultado` | Lógica de contagio, recuperación y conteo. |
| **Vista** | `VistaConsola` | Muestra el avance en consola. |
| **Controlador** | `ControladorSimulacion` | Ejecuta los pasos y guarda el CSV. |

---

## 5. Estructura del proyecto

```text
Practica_N.4/
├── src/
│   └── main/
│       └── java/
│           ├── controller/
│           │   └── ControladorSimulacion.java
│           ├── model/
│           │   ├── Estado.java
│           │   ├── Individuo.java
│           │   ├── ModeloSIR.java
│           │   └── Resultado.java
│           ├── view/
│           │   └── VistaConsola.java
│           └── Main.java
├── out/
├── resultados_java.csv
└── README.md
```

---

## 6. Cómo ejecutar el proyecto

Se requiere un **JDK** (Java Development Kit). Desde la carpeta del proyecto:

```bash
javac -encoding UTF-8 -d out -sourcepath src/main/java src/main/java/Main.java
java -cp out Main
```

---

## 7. Salida esperada

La consola muestra los valores de `S`, `I` y `R` en cada paso, del 0 al 100. Además, se genera el archivo `resultados_java.csv` en la carpeta desde la que se ejecuta el programa, con este formato:

```text
tiempo,susceptibles,infectados,recuperados
0,80,20,0
1,0,99,1
2,0,88,12
```

---

## 8. Resultados

Los siguientes datos corresponden a una ejecución registrada en `resultados_java.csv`:

| Paso | Susceptibles | Infectados | Recuperados |
| ---: | ---: | ---: | ---: |
| 0 | 80 | 20 | 0 |
| 1 | 0 | 99 | 1 |
| 5 | 0 | 63 | 37 |
| 10 | 0 | 37 | 63 |
| 20 | 0 | 15 | 85 |
| 30 | 0 | 7 | 93 |
| 40 | 0 | 1 | 99 |
| 66 | 0 | 0 | 100 |

### Interpretación

* El pico de infectados ocurre en el **paso 1**, con 99 personas.
* Todos los susceptibles se contagian en el primer paso: con 20 infectados y `beta = 0.50`, la probabilidad de no contagiarse es casi nula.
* Después solo hay recuperaciones, por lo que los infectados disminuyen.
* La epidemia termina en el **paso 66**, con los 100 individuos recuperados.

Al no usar una semilla fija, los valores pueden variar entre ejecuciones.

---

## 9. Declaración de uso de Inteligencia Artificial

Se utilizó Inteligencia Artificial **únicamente para cosas puntuales**, como apoyo de consulta durante el desarrollo del proyecto:

* Aclarar dudas sobre el modelo epidemiológico **SIR**.
* Consultar detalles de sintaxis en **Java**.
* Apoyar en la redacción de la documentación.

La Inteligencia Artificial fue una herramienta de apoyo y no sustituyó el trabajo propio. El diseño, la implementación, las pruebas y la interpretación de los resultados fueron revisados por el autor, quien comprende el funcionamiento del proyecto.

## 10. Referencias

* Material de clase de la asignatura **Simulación**.
* Oracle. *Java Platform, Standard Edition Documentation*.
