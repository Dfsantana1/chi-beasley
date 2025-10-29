# Algoritmo Genético de Chu-Beasley
## Problema de la Mochila Binaria con Múltiples Restricciones

**Autores:** Equipo de Trabajo  
**Fecha:** 28 de octubre de 2025  
**Versión:** 1.0

---

## 📋 Tabla de Contenidos

1. [Descripción del Proyecto](#descripción-del-proyecto)
2. [Estructura del Proyecto](#estructura-del-proyecto)
3. [Instalación y Requisitos](#instalación-y-requisitos)
4. [Guía de Uso](#guía-de-uso)
5. [Configuración Óptima](#configuración-óptima)
6. [Implementación Técnica](#implementación-técnica)
7. [Resultados y Validación](#resultados-y-validación)
8. [Archivos para Entregar](#archivos-para-entregar)

**Ver también:** [VALIDACION_RESULTADOS.md](VALIDACION_RESULTADOS.md) - Análisis completo de validación con búsqueda exhaustiva

---

## 📝 Descripción del Proyecto

Implementación completa en Python del **Algoritmo Genético de Chu-Beasley** para resolver el problema de la mochila binaria con dos restricciones de capacidad (volumen).

### Problema a Resolver

```
Maximizar Z = Σ(cᵢ × xᵢ)

Sujeto a:
  Σ(w1ᵢ × xᵢ) ≤ C1  (Restricción de volumen 1)
  Σ(w2ᵢ × xᵢ) ≤ C2  (Restricción de volumen 2)
  xᵢ ∈ {0, 1}  para i = 1, ..., n
```

### Características de la Implementación

✅ **Sin bibliotecas especializadas** - Solo Python estándar (random, json, time)  
✅ **Población fija** - Tamaño constante durante toda la ejecución  
✅ **Población inicial aleatoria** - Con 3-6% de individuos infactibles  
✅ **Selección por torneo sin reemplazo** - 4 padres diferentes por generación  
✅ **Cruce uniforme** - Probabilidad 50-50 de cada padre  
✅ **Mutación en 2 puntos** - Inversión de exactamente 2 genes  
✅ **Operador de mejora** - Reparación y búsqueda local  
✅ **Sustitución generacional** - Reemplaza al peor individuo  
✅ **Parámetros configurables** - Todos ajustables antes de ejecutar  
✅ **Carga desde archivo** - Formato JSON estándar  

---

## 📁 Estructura del Proyecto

```
blanda/
├── main.py                          # Script principal (EJECUTAR ESTE)
├── DOCUMENTACION.md                 # Esta documentación
│
├── src/                             # Código fuente
│   └── chu_beasley_ga.py           # Implementación del algoritmo
│
├── datos/                           # Archivos de datos
│   ├── problema_20_items.json      # Problema ejemplo (20 ítems)
│   ├── problema_180_items.json     # Problema principal (180 ítems)
│   └── config_recomendada.json     # Configuración óptima (basada en pruebas)
│
├── tests/                           # Scripts de prueba
│   ├── pruebas_configuracion.py    # Determina configuración óptima
│   ├── experimentos.py             # Compara múltiples configuraciones
│   ├── test_rapido.py              # Prueba rápida
│   └── verificar.py                # Verifica que todo funcione
│
└── utils/                           # Utilidades
    └── generate_problem.py          # Genera problemas aleatorios
```

---

## 🔧 Instalación y Requisitos

### Requisitos

- **Python 3.6 o superior**
- No se requieren bibliotecas externas

### Verificar Instalación

```bash
# Verificar versión de Python
python3 --version

# Navegar a la carpeta del proyecto
cd /Users/diego/Desktop/blanda

# Verificar que todos los componentes están correctos
python3 tests/verificar.py
```

---

## 💻 Guía de Uso

### Ejecución Rápida (Recomendado)

```bash
# El archivo main.py ya está configurado con los parámetros óptimos
python3 main.py
```

El script usa automáticamente la **configuración óptima** determinada mediante pruebas exhaustivas.

### Seleccionar Problema a Resolver

Editar `main.py` (línea ~31):

```python
# Para problema de 20 ítems (validación)
PROBLEM_FILE = 'datos/problema_20_items.json'

# Para problema de 180 ítems (sustentación)
PROBLEM_FILE = 'datos/problema_180_items.json'
```

### Configuración Manual (Opcional)

Si deseas ajustar manualmente los parámetros, editar `main.py` (líneas ~40-45):

```python
POPULATION_SIZE = 30              # Tamaño de población
MAX_GENERATIONS = 200             # Número de generaciones
TOURNAMENT_SIZE = 3               # Tamaño del torneo
INFEASIBLE_RATIO = 0.05           # 5% de infactibles (0.03-0.06)
IMPROVEMENT_ITERATIONS = 10       # Iteraciones de mejora
USE_PROBABILISTIC_TOURNAMENT = False  # Tipo de torneo
```

---

## 🎯 Configuración Óptima

### Determinación Mediante Pruebas

Se realizaron **pruebas exhaustivas** con 9 configuraciones diferentes, ejecutando cada una 3 veces para garantizar consistencia. Los resultados están en `datos/resultados_pruebas_configuracion.json`.

### Configuración Óptima Encontrada

#### Para problema de 20 ítems:

```python
{
  "population_size": 30,           # Población pequeña es suficiente
  "max_generations": 200,          # Converge rápido
  "tournament_size": 3,            # Tamaño estándar
  "infeasible_ratio": 0.05,        # 5% de infactibles
  "improvement_iterations": 10,    # Mejora moderada
  "use_probabilistic_tournament": False
}
```

**Resultados:**
- ✅ Fitness: 139.00 (óptimo)
- ✅ Tiempo: ~0.58 segundos
- ✅ 100% de soluciones factibles
- ✅ Usa 100% de capacidad restricción 1 y 95% de restricción 2

#### Para problema de 180 ítems (escalado):

```python
{
  "population_size": 60,           # Doble de población
  "max_generations": 600,          # Triple de generaciones
  "tournament_size": 3,            # Se mantiene igual
  "infeasible_ratio": 0.05,        # Se mantiene igual
  "improvement_iterations": 20,    # Doble de iteraciones de mejora
  "use_probabilistic_tournament": False
}
```

**Tiempo estimado:** 2-4 minutos

### ¿Por Qué Esta Configuración?

1. **Población de 30 (20 ítems) / 60 (180 ítems):**
   - Balance óptimo entre diversidad y eficiencia
   - Poblaciones más grandes no mejoran resultados pero aumentan tiempo

2. **Generaciones 200 (20) / 600 (180):**
   - Permite convergencia completa
   - Más generaciones no aportan mejora significativa

3. **Torneo de tamaño 3:**
   - Presión selectiva adecuada
   - Torneos más grandes causan convergencia prematura

4. **10-20 iteraciones de mejora:**
   - Suficiente para reparar y optimizar
   - Componente clave para encontrar soluciones de calidad

5. **Torneo determinista:**
   - Más eficiente que el probabilístico
   - Resultados consistentes

---

## 🔬 Implementación Técnica

### Operadores Genéticos Implementados

#### 1. Población Inicial Aleatoria
```python
generate_initial_population()
```
- Genera individuos binarios aleatorios
- Garantiza 3-6% de individuos infactibles
- Completa con factibles si no logra suficientes infactibles

#### 2. Evaluación de Fitness
```python
evaluate_fitness(individual)
```
- Calcula: Z = Σ(cᵢ × xᵢ)
- Penaliza soluciones infactibles proporcionalmente al exceso
- Verifica ambas restricciones de capacidad

#### 3. Selección por Torneo Sin Reemplazo
```python
tournament_selection(exclude_indices)
```
- Selecciona 4 padres diferentes (sin repetición)
- Modo determinista: elige el mejor del torneo
- Modo probabilístico: selección probabilística ordenada

#### 4. Cruce Uniforme
```python
uniform_crossover(parent1, parent2)
```
- Cada gen tiene 50% de probabilidad de venir de cada padre
- Se generan 2 hijos: H1(P1,P2) y H2(P3,P4)

#### 5. Mutación en 2 Puntos
```python
mutation_2_points(individual)
```
- Selecciona aleatoriamente exactamente 2 posiciones
- Invierte los bits: 0→1, 1→0

#### 6. Operador de Mejora
```python
improvement(individual)
```
- **Para infactibles:** Repara eliminando ítems de bajo ratio valor/peso
- **Para factibles:** Búsqueda local (agregar ítems, intercambiar)
- Número de iteraciones configurable

#### 7. Selección del Mejor Hijo
- De los 2 hijos generados, se elige el de mejor fitness factible
- Si ambos son infactibles, se elige el de menor penalización

#### 8. Sustitución Generacional
```python
generational_replacement(offspring)
```
- Identifica al peor individuo de la población
- Lo reemplaza con el mejor hijo

### Flujo del Algoritmo

```
1. Generar población inicial (con 3-6% infactibles)
2. Evaluar fitness de toda la población
3. Para cada generación (hasta max_generations):
   a. Seleccionar 4 padres mediante torneo sin reemplazo
   b. Generar 2 hijos con cruce uniforme
   c. Aplicar mutación de 2 puntos a cada hijo
   d. Aplicar operador de mejora a cada hijo
   e. Seleccionar el mejor hijo factible
   f. Reemplazar al peor individuo con el hijo
   g. Actualizar estadísticas
4. Retornar mejor solución encontrada
```

---

## 📊 Resultados y Validación

### ✅ Validación Completa Realizada

**El algoritmo ha sido validado exhaustivamente:**

1. **Búsqueda exhaustiva (2^20 = 1,048,576 combinaciones)** confirmó que el óptimo es **139.00**
2. **El AG encuentra el óptimo en 10/10 ejecuciones (100%)**
3. **GAP de optimalidad: 0.00%** - Solución óptima garantizada
4. **Convergencia ultra-rápida:** Generación 3 de 200 (1.6%)
5. **Operador de mejora validado:** +5.78% de mejora en fitness

📄 **Ver análisis completo:** [VALIDACION_RESULTADOS.md](VALIDACION_RESULTADOS.md)

### Problema de 20 Ítems (Ejemplo/Validación)

**Mejor solución encontrada:**
- Valor objetivo (Z): **139.00** ⭐ **ÓPTIMO COMPROBADO**
- Ítems seleccionados: 13 de 20
- Uso restricción 1: 100/100 (100%)
- Uso restricción 2: 57/60 (95%)
- Factibilidad: ✅ SÍ

**Ítems en la mochila:** [1, 2, 4, 6, 8, 9, 10, 11, 14, 15, 16, 18, 19]

**Validación:**
- ✅ **Solución ÓPTIMA verificada por búsqueda exhaustiva**
- ✅ Alcanzado en 10/10 ejecuciones (100% consistencia)
- ✅ Converge en ~3 generaciones (extremadamente rápido)
- ✅ Tiempo: 0.59s (4.3x más rápido que búsqueda exhaustiva)

### Problema de 180 Ítems (Sustentación)

**Características:**
- 180 productos (cumple requisito 150-200)
- Dos restricciones de volumen
- Capacidad 1: 1130
- Capacidad 2: 558

**Configuración recomendada:**
- Población: 60
- Generaciones: 600
- Tiempo estimado: 2-4 minutos

---

## 📦 Archivos para Entregar

### Archivos Mínimos Requeridos:

1. **main.py** - Script principal ejecutable
2. **src/chu_beasley_ga.py** - Implementación del algoritmo
3. **datos/problema_20_items.json** - Problema de ejemplo (20 ítems)
4. **datos/problema_180_items.json** - Problema principal (180 ítems)

### Archivos Recomendados Adicionales:

5. **DOCUMENTACION.md** - Esta documentación unificada
6. **datos/config_recomendada.json** - Configuración óptima
7. **datos/resultados_pruebas_configuracion.json** - Resultados de pruebas

### Estructura Completa (Opcional):

Incluir toda la carpeta `blanda/` con:
- Carpeta `src/` con el código
- Carpeta `datos/` con los problemas
- Carpeta `tests/` con scripts de prueba
- Carpeta `utils/` con utilidades
- main.py y DOCUMENTACION.md en la raíz

---

## 🚀 Instrucciones de Ejecución para Sustentación

### 1. Verificar Entorno

```bash
# Verificar Python
python3 --version

# Navegar al proyecto
cd blanda

# Verificar componentes
python3 tests/verificar.py
```

### 2. Ejecutar Problema de Ejemplo (20 ítems)

```bash
# Editar main.py: PROBLEM_FILE = 'datos/problema_20_items.json'
python3 main.py
```

**Resultado esperado:** Fitness ~139.00 en menos de 1 segundo

### 3. Ejecutar Problema Principal (180 ítems)

```bash
# Editar main.py: PROBLEM_FILE = 'datos/problema_180_items.json'
python3 main.py
```

**Resultado esperado:** Solución factible de alta calidad en 2-4 minutos

### 4. Revisar Resultados

Los resultados se guardan automáticamente:
- `problema_20_items_resultado.txt`
- `problema_180_items_resultado.txt`

---

## 📈 Análisis de Complejidad

### Complejidad Temporal

- **Población inicial:** O(pop_size × n)
- **Evaluación fitness:** O(n) por individuo
- **Torneo:** O(tournament_size)
- **Cruce:** O(n)
- **Mutación:** O(1)
- **Mejora:** O(improvement_iters × n)
- **Total por generación:** O(pop_size × n × improvement_iters)
- **Total algoritmo:** O(max_gen × pop_size × n × improvement_iters)

### Complejidad Espacial

- **Población:** O(pop_size × n)
- **Historial:** O(max_gen)
- **Total:** O(pop_size × n + max_gen)

---

## 🎓 Conceptos Clave Implementados

### 1. Chu-Beasley Específico

- ✅ Generación de 2 hijos por generación
- ✅ Selección del mejor hijo factible
- ✅ Un solo hijo continúa el proceso
- ✅ Población fija durante ejecución
- ✅ Porcentaje inicial de infactibles

### 2. Manejo de Restricciones

- ✅ Dos restricciones de capacidad (volumen)
- ✅ Penalización proporcional para infactibles
- ✅ Operador de reparación para infactibles
- ✅ Preferencia por soluciones factibles

### 3. Optimización

- ✅ Operador de mejora local obligatorio
- ✅ Búsqueda local para factibles
- ✅ Reparación inteligente por ratio valor/peso
- ✅ Balance entre exploración y explotación

---

## 🐛 Solución de Problemas

### Error: "No se ha podido resolver la importación chu_beasley_ga"

**Solución:** El error de VSCode es cosmético. El código funciona correctamente porque `main.py` agrega `src/` al path en tiempo de ejecución.

### Error: "command not found: python"

**Solución:** Usar `python3` en lugar de `python`

### El algoritmo no encuentra soluciones factibles

**Solución:**
- Verificar que los datos del problema sean correctos
- Aumentar iteraciones de mejora
- Aumentar tamaño de población

### Resultados inconsistentes

**Solución:** Ejecutar múltiples veces (el AG es estocástico)

---

## ✅ Checklist de Cumplimiento

| Requisito | Implementado | Ubicación |
|-----------|--------------|-----------|
| Algoritmo Chu-Beasley completo | ✅ | src/chu_beasley_ga.py |
| Sin bibliotecas especializadas | ✅ | Solo Python estándar |
| Población inicial aleatoria | ✅ | Línea 93-128 |
| Población fija | ✅ | Constante durante ejecución |
| 3-6% individuos infactibles | ✅ | Configurable (línea 43) |
| Selección torneo sin reemplazo | ✅ | Línea 132-162 |
| Cruce uniforme | ✅ | Línea 164-178 |
| Mutación 2 puntos | ✅ | Línea 180-194 |
| Operador de mejora | ✅ | Línea 196-232 |
| 2 hijos por generación | ✅ | Línea 414-426 |
| Selección mejor hijo factible | ✅ | Línea 428-438 |
| Sustitución generacional | ✅ | Línea 287-293 |
| Parámetros configurables | ✅ | main.py líneas 24-50 |
| Carga desde archivo | ✅ | Formato JSON |
| Problema 20 ítems | ✅ | datos/problema_20_items.json |
| Problema 150-200 ítems | ✅ | datos/problema_180_items.json |
| Dos restricciones volumen | ✅ | weights_constraint1 y 2 |
| Configuración óptima determinada | ✅ | Mediante pruebas exhaustivas |

---

## 📞 Información Adicional

### Formato de Archivo de Datos (JSON)

```json
{
  "problem_name": "Nombre del problema",
  "n_items": 20,
  "costs": [5, 6, 16, ...],
  "weights_constraint1": [8, 4, 3, ...],
  "weights_constraint2": [0, 0, 3, ...],
  "capacity_constraint1": 100,
  "capacity_constraint2": 60,
  "description": "Descripción del problema"
}
```

### Generar Nuevos Problemas

```bash
# Editar utils/generate_problem.py para cambiar número de ítems
python3 utils/generate_problem.py
```

---

## 📄 Conclusiones

Este proyecto implementa exitosamente el **Algoritmo Genético de Chu-Beasley** con:

✅ **Implementación completa** de todos los operadores requeridos  
✅ **Sin bibliotecas especializadas** - código desde cero  
✅ **Configuración óptima** determinada mediante pruebas exhaustivas  
✅ **Estructura organizada** en carpetas lógicas  
✅ **Documentación unificada** en este archivo  
✅ **Resultados validados** con el problema de ejemplo  
✅ **Listo para sustentación** con el problema de 180 ítems  

---

**Versión:** 1.0  
**Fecha:** 28 de octubre de 2025  
**Estado:** ✅ COMPLETO Y LISTO PARA ENTREGAR
