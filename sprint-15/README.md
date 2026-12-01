# README · Sprint 15
## Seguimiento de experimentos y reproducibilidad

**Equipo:** Las Guerreras  
**Proyecto:** AgroVisión IA  
**Sprint:** 15  
**Sesión:** Seguimiento de experimentos en clase

---

### 1. Objetivo de la sesión

Preparar un sistema de seguimiento de experimentos que permita registrar, comparar y reproducir los resultados de los distintos modelos de Machine Learning utilizados en AgroVisión IA.


### 2. Actividades realizadas

**A1. Fijación de semillas**

Se trabaja con una función `fijar_semillas(semilla)` para garantizar que los resultados sean reproducibles.

Se fijan las semillas de:
- `random`
- `numpy`
- `PYTHONHASHSEED`

También se crea un generador mediante `np.random.default_rng(semilla)`.

Se utiliza la semilla 42 como referencia.

**A2. Ficha del entorno**

Se registran las versiones de las principales herramientas utilizadas:

| Herramienta | Versión del cuaderno |
|---|---|
| Python | 3.13.18 |
| NumPy | 2.4.6 |
| Pandas | 2.2.3 |
| Scikit-learn | 1.6.1 |

Esta información permite identificar el entorno de ejecución y facilitar la reproducción de los experimentos.

**A3. Registro de experimentos**

Se prepara un registro en formato CSV para guardar cada experimento.

Archivo previsto: `experimentos/registro.csv`

El registro contiene 12 campos:

- `id`
- `fecha`
- `responsable`
- `modelo`
- `hiperparametros`
- `datos_hash`
- `semilla`
- `metrica`
- `valor_cv`
- `desv_cv`
- `tiempo_s`
- `notas`

Se comprueba que el registro añade filas sin repetir la cabecera y asigna identificadores consecutivos.

**A4. Preparación y comparación de modelos**

El cuaderno de prácticas utiliza un conjunto de datos de reservas de TurisData para aprender a comparar modelos mediante validación cruzada.

Se trabajan los siguientes modelos:

1. Baseline.
2. Regresión logística.
3. Random Forest.
4. HistGradientBoosting.

La evaluación utiliza:
- Validación cruzada estratificada de 5 particiones.
- Métrica AUC.
- Media y desviación de los resultados.
- Tiempo de ejecución.

El conjunto de test se reserva para la evaluación final y no se utiliza durante la comparación inicial.

### 3. Resultados del ejercicio de prácticas

Los resultados esperados en el cuaderno de TurisData son:

| Modelo | AUC medio |
|---|---:|
| Baseline | 0,5000 |
| Regresión logística | 0,7550 |
| Random Forest | 0,7393 |
| HistGradientBoosting | 0,7275 |

**Candidato provisional del ejercicio:** Regresión logística.

Estos valores corresponden exclusivamente al ejercicio de TurisData y no representan resultados de AgroVisión IA.

### 4. Aplicación al proyecto AgroVisión IA

Los conocimientos de esta sesión se aplicarán al proyecto mediante:

- Fijación de una semilla común para los experimentos.
- Registro de cada modelo probado.
- Identificación de los hiperparámetros utilizados.
- Conservación de la huella de los datos para detectar cambios.
- Comparación de modelos mediante métricas comunes.
- Selección justificada de un candidato provisional.

La elección del modelo definitivo dependerá de los resultados obtenidos con los datos y las pruebas reales del proyecto.

### 5. Organización de archivos

Estructura propuesta para el repositorio:

```text
AgroVision-IA/
│
├── sprint-15/
│   ├── README.md
│   ├── 03_modelos.ipynb
│   └── experimentos/
│       └── registro.csv
│
├── datos/
│
└── documentacion/
```

El registro CSV deberá conservarse junto con los experimentos para poder consultar el historial de pruebas.

### 6. Reparto de responsabilidades

El trabajo se realiza de forma colaborativa entre las integrantes de Las Guerreras.

Cada integrante deberá documentar sus experimentos indicando:
- Modelo utilizado.
- Hiperparámetros.
- Semilla.
- Métricas obtenidas.
- Tiempo de ejecución.
- Observaciones y conclusiones.

### 7. Checklist de la sesión

- [x] Comprender la importancia de fijar semillas.
- [x] Practicar la creación de la función `fijar_semillas()`.
- [x] Identificar las versiones del entorno.
- [x] Practicar la creación de un registro CSV.
- [x] Comprender el funcionamiento de la validación cruzada.
- [x] Comparar modelos mediante AUC.
- [x] Identificar un candidato provisional en el ejercicio.


### 8. Conclusión

En esta sesión hemos aprendido que no basta con entrenar varios modelos y elegir el que obtiene una métrica más alta. Es necesario registrar cada experimento, controlar las condiciones de ejecución y comprobar que los resultados pueden reproducirse.

