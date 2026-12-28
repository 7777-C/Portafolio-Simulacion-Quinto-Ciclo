# Simulación del Modelo Epidemiológico SIR

**Asignatura:** Simulación  
**Ciclo:** 5to  
**Práctica Nro.:** 04  
**Título:** Simulación estocástica del modelo epidemiológico SIR  
**Autor:** Mark González  
**Docente:** Ing. José Guamán  

---

## 1. Descripción del proyecto

Aplicación de consola en **Java** que simula la propagación de una enfermedad con el modelo **SIR**.

**Propósito:** observar cómo cambia la cantidad de personas susceptibles (S), infectadas (I) y recuperadas (R) a lo largo del tiempo.

**Problema que resuelve:** permite estudiar el comportamiento de una epidemia sin experimentar con una población real.

---

## 2. Tecnologías utilizadas

| Tecnología | Uso |
| --- | --- |
| **Java (JDK)** | Lenguaje principal |
| **CSV** | Exportación de resultados |
| **MVC** | Patrón de arquitectura |

No usa frameworks, librerías externas, base de datos ni credenciales.

---

## 3. Instalación

Solo se necesita tener instalado un **JDK**. No hay dependencias que descargar.

Desde la carpeta del proyecto, compila con:

```bash
javac -encoding UTF-8 -d out -sourcepath src/main/java src/main/java/Main.java
```

---

## 4. Uso

```bash
java -cp out Main
```

El programa muestra cada paso en consola y genera `resultados_java.csv`.

Ejemplo del archivo generado:

```text
tiempo,susceptibles,infectados,recuperados
0,80,20,0
1,0,99,1
2,0,88,12
```

---

## 5. Configuración

| Parámetro | Valor | Descripción |
| --- | ---: | --- |
| `poblacionTotal` | 100 | Número de individuos |
| `infectadosIniciales` | 20 | Infectados al inicio |
| `beta` | 0.50 | Probabilidad de contagio por cada par infectado-susceptible |
| `gamma` | 0.10 | Probabilidad de recuperación por paso |
| `pasosSimulacion` | 100 | Pasos simulados |

Los parámetros se cambian en `Main.java`. No se requieren variables de entorno.

---

## 6. Estructura del proyecto

```text
Practica_N.4/
├── src/main/java/
│   ├── controller/          # Ejecuta la simulación y guarda el CSV
│   │   └── ControladorSimulacion.java
│   ├── model/               # Lógica del modelo SIR
│   │   ├── Estado.java
│   │   ├── Individuo.java
│   │   ├── ModeloSIR.java
│   │   └── Resultado.java
│   ├── view/                # Salida en consola
│   │   └── VistaConsola.java
│   └── Main.java            # Punto de entrada
├── out/                     # Clases compiladas
├── resultados_java.csv      # Resultados
└── README.md
```

---

## 7. Información adicional

### Funcionalidades

* Simulación individuo por individuo.
* Contagios y recuperaciones aleatorios.
* Visualización de cada paso en consola.
* Exportación de resultados a CSV.

### Capturas

![Salida en consola](captura_consola.png)

### API interna

El proyecto no expone una API web. Sus métodos principales son:

| Método | Función |
| --- | --- |
| `avanzarPaso()` | Calcula contagios y recuperaciones |
| `obtenerResultadoActual()` | Cuenta S, I y R |
| `ejecutar()` | Coordina la simulación |
| `toCSV()` | Convierte un resultado a formato CSV |

### Resultados

| Paso | S | I | R |
| ---: | ---: | ---: | ---: |
| 0 | 80 | 20 | 0 |
| 1 | 0 | 99 | 1 |
| 10 | 0 | 37 | 63 |
| 20 | 0 | 15 | 85 |
| 40 | 0 | 1 | 99 |
| 66 | 0 | 0 | 100 |

En esta ejecución el pico es de 99 infectados en el paso 1, y desde el paso 66 ya no quedan infectados. Los valores varían entre ejecuciones porque no se usa una semilla fija.

### Contribuciones

1. Haz un fork del repositorio.
2. Crea una rama `feature/nombre-del-cambio`.
3. Envía un Pull Request a `main`.

### Licencia

Proyecto con fines académicos. No tiene una licencia de código abierto definida.

### Enlaces relacionados

* [Documentación de Java](https://docs.oracle.com/en/java/)

### Declaración de uso de Inteligencia Artificial

Se utilizó Inteligencia Artificial **únicamente para cosas puntuales**, como apoyo para aclarar dudas sobre el modelo SIR, consultar sintaxis de Java y redactar la documentación. El trabajo fue revisado por el autor, quien comprende su funcionamiento.
