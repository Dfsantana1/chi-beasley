# Algoritmo Genético de Chu-Beasley

Implementación en Python del algoritmo de Chu-Beasley para el problema de la mochila binaria con múltiples restricciones.

## 🚀 Inicio Rápido

```bash
# Ejecutar el algoritmo
python3 main.py
```

## 📖 Documentación Completa

Ver **[DOCUMENTACION.md](DOCUMENTACION.md)** para:
- Guía completa de uso
- Configuración óptima (determinada mediante pruebas)
- Detalles técnicos de implementación
- Instrucciones de ejecución para sustentación
- Resultados y validación

Ver **[VALIDACION_RESULTADOS.md](VALIDACION_RESULTADOS.md)** para:
- ✅ Validación con búsqueda exhaustiva (óptimo = 139.00)
- ✅ Análisis del operador de mejora (+5.78% fitness)
- ✅ GAP de optimalidad: 0.00% (encuentra el óptimo en 100% de ejecuciones)
- ✅ Convergencia en generación 3/200 (1.6%)

## 📁 Estructura

```
blanda/
├── main.py                      # ⭐ EJECUTAR ESTE ARCHIVO
├── DOCUMENTACION.md             # 📖 Documentación completa
├── src/                         # Código fuente
│   └── chu_beasley_ga.py
├── datos/                       # Archivos de datos
│   ├── problema_20_items.json   # Problema ejemplo
│   ├── problema_180_items.json  # Problema principal
│   └── config_recomendada.json  # Configuración óptima
├── tests/                       # Scripts de prueba
└── utils/                       # Utilidades
```

## ⚙️ Configuración Óptima (Basada en Pruebas y Validada)

El algoritmo usa automáticamente la configuración óptima determinada mediante pruebas exhaustivas y validada con búsqueda exhaustiva:

- **20 ítems:** Población=30, Generaciones=200, Tiempo=0.59s, **Fitness=139.00 (ÓPTIMO)** ✅
- **180 ítems:** Población=60, Generaciones=600, Tiempo=2-4min

**Validación:** El algoritmo encuentra el óptimo global en **10/10 ejecuciones (100%)**

## ✅ Características Implementadas

✅ Población inicial aleatoria (3-6% infactibles)  
✅ Selección por torneo sin reemplazo  
✅ Cruce uniforme  
✅ Mutación en 2 puntos  
✅ Operador de mejora/reparación (+5.78% fitness validado)  
✅ Sustitución generacional  
✅ Sin bibliotecas especializadas  
✅ **Configuración óptima determinada por pruebas**  
✅ **VALIDADO: Encuentra óptimo en 100% de ejecuciones**  
✅ **GAP de optimalidad: 0.00%**  

## 📦 Archivos para Entregar

**Mínimo:**
1. main.py
2. src/chu_beasley_ga.py
3. datos/problema_20_items.json
4. datos/problema_180_items.json

**Recomendado:** Incluir carpeta completa con documentación

## 👥 Equipo

Proyecto de Algoritmos Genéticos - 2025
