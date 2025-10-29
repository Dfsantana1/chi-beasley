"""
Script principal para ejecutar el Algoritmo Genético de Chu-Beasley
para el Problema de la Mochila Binaria
"""

import sys
import os
import json

# Agregar el directorio src al path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from chu_beasley_ga import ChuBeasleyGA, load_problem_from_file


def main():
    """
    Función principal que ejecuta el algoritmo con parámetros configurables.
    """
    
    print("\n" + "=" * 70)
    print("  ALGORITMO GENÉTICO DE CHU-BEASLEY")
    print("  Problema de la Mochila Binaria con Múltiples Restricciones")
    print("=" * 70 + "\n")
    
    # ====================================================================
    # PARÁMETROS CONFIGURABLES
    # ====================================================================
    
    # Archivo del problema a resolver
    # Opciones: 'problema_20_items.json' (ejemplo), 'problema_180_items.json' (sustentación)
    PROBLEM_FILE = 'datos/problema_180_items.json'
    
    # Cargar configuración recomendada (basada en pruebas)
    try:
        with open('datos/config_recomendada.json', 'r') as f:
            config_recomendada = json.load(f)
            usar_config_recomendada = True
    except:
        usar_config_recomendada = False
    
    # Parámetros del Algoritmo Genético (si no se usa configuración recomendada)
    POPULATION_SIZE = 30              # Tamaño de la población (fijo)
    MAX_GENERATIONS = 200             # Número máximo de generaciones
    TOURNAMENT_SIZE = 3               # Tamaño del torneo (2-5 recomendado)
    INFEASIBLE_RATIO = 0.05           # Porcentaje de individuos infactibles (3-6% = 0.03-0.06)
    IMPROVEMENT_ITERATIONS = 10       # Iteraciones del operador de mejora
    
    # Tipo de torneo: False = Determinista, True = Probabilístico
    USE_PROBABILISTIC_TOURNAMENT = False
    TOURNAMENT_PROBABILITY = 0.8  # Solo para torneo probabilístico
    
    # ====================================================================
    # CARGAR PROBLEMA
    # ====================================================================
    
    print(f"Cargando problema desde: {PROBLEM_FILE}")
    try:
        problem_data = load_problem_from_file(PROBLEM_FILE)
        print(f"✓ Problema cargado exitosamente: {problem_data['problem_name']}")
        print(f"  - Número de ítems: {problem_data['n_items']}")
        print(f"  - Capacidad restricción 1: {problem_data['capacity_constraint1']}")
        print(f"  - Capacidad restricción 2: {problem_data['capacity_constraint2']}")
        print()
    except FileNotFoundError:
        print(f"✗ Error: No se encontró el archivo '{PROBLEM_FILE}'")
        print("  Archivos disponibles:")
        print("    - datos/problema_20_items.json (ejemplo de 20 ítems)")
        print("    - datos/problema_180_items.json (problema principal)")
        sys.exit(1)
    except Exception as e:
        print(f"✗ Error al cargar el problema: {e}")
        sys.exit(1)
    
    # ====================================================================
    # CONFIGURAR ALGORITMO
    # ====================================================================
    
    # Detectar qué problema se está usando y cargar configuración apropiada
    if usar_config_recomendada:
        if '20' in PROBLEM_FILE:
            params_ag = config_recomendada['problema_20_items']
            print("✓ Usando configuración recomendada para 20 ítems (basada en pruebas)")
        elif '180' in PROBLEM_FILE:
            params_ag = config_recomendada['problema_180_items']
            print("✓ Usando configuración recomendada para 180 ítems (escalada)")
        else:
            params_ag = config_recomendada['problema_20_items']
            print("⚠ Usando configuración por defecto")
    else:
        params_ag = {
            'population_size': POPULATION_SIZE,
            'max_generations': MAX_GENERATIONS,
            'tournament_size': TOURNAMENT_SIZE,
            'infeasible_ratio': INFEASIBLE_RATIO,
            'improvement_iterations': IMPROVEMENT_ITERATIONS,
            'use_probabilistic_tournament': USE_PROBABILISTIC_TOURNAMENT,
            'tournament_prob': TOURNAMENT_PROBABILITY,
        }
    
    config = {
        # Datos del problema
        'n_items': problem_data['n_items'],
        'costs': problem_data['costs'],
        'weights_constraint1': problem_data['weights_constraint1'],
        'weights_constraint2': problem_data['weights_constraint2'],
        'capacity_constraint1': problem_data['capacity_constraint1'],
        'capacity_constraint2': problem_data['capacity_constraint2'],
        
        # Parámetros del AG
        **params_ag
    }
    
    # ====================================================================
    # EJECUTAR ALGORITMO
    # ====================================================================
    
    print("Configuración del Algoritmo:")
    print(f"  - Tamaño de población: {params_ag['population_size']}")
    print(f"  - Generaciones máximas: {params_ag['max_generations']}")
    print(f"  - Tamaño del torneo: {params_ag['tournament_size']}")
    print(f"  - Ratio de infactibles: {params_ag['infeasible_ratio']*100:.1f}%")
    print(f"  - Torneo probabilístico: {'Sí' if params_ag['use_probabilistic_tournament'] else 'No (Determinista)'}")
    print(f"  - Iteraciones de mejora: {params_ag['improvement_iterations']}")
    print()
    
    input("Presiona ENTER para iniciar la ejecución...")
    print()
    
    # Crear y ejecutar el algoritmo
    ga = ChuBeasleyGA(config)
    ga.run()
    
    # ====================================================================
    # GUARDAR RESULTADOS
    # ====================================================================
    
    if ga.best_solution is not None:
        output_file = PROBLEM_FILE.replace('.json', '_resultado.txt').replace('datos/', '')
        
        with open(output_file, 'w') as f:
            f.write("=" * 70 + "\n")
            f.write("RESULTADOS DEL ALGORITMO GENÉTICO DE CHU-BEASLEY\n")
            f.write("=" * 70 + "\n\n")
            
            f.write(f"Problema: {problem_data['problem_name']}\n")
            f.write(f"Archivo: {PROBLEM_FILE}\n\n")
            
            f.write("PARÁMETROS DEL ALGORITMO:\n")
            f.write(f"  - Tamaño de población: {params_ag['population_size']}\n")
            f.write(f"  - Generaciones ejecutadas: {params_ag['max_generations']}\n")
            f.write(f"  - Tamaño del torneo: {params_ag['tournament_size']}\n")
            f.write(f"  - Ratio de infactibles inicial: {params_ag['infeasible_ratio']*100:.1f}%\n\n")
            
            f.write("MEJOR SOLUCIÓN ENCONTRADA:\n")
            f.write(f"  - Valor objetivo (Z): {ga.best_fitness:.2f}\n")
            
            weight1 = sum(ga.best_solution[i] * problem_data['weights_constraint1'][i] 
                         for i in range(problem_data['n_items']))
            weight2 = sum(ga.best_solution[i] * problem_data['weights_constraint2'][i] 
                         for i in range(problem_data['n_items']))
            
            f.write(f"  - Restricción 1: {weight1:.2f} / {problem_data['capacity_constraint1']}\n")
            f.write(f"  - Restricción 2: {weight2:.2f} / {problem_data['capacity_constraint2']}\n")
            f.write(f"  - Ítems seleccionados: {sum(ga.best_solution)} / {problem_data['n_items']}\n")
            f.write(f"  - Factibilidad: {'SÍ' if ga.is_feasible(ga.best_solution) else 'NO'}\n\n")
            
            f.write("ÍTEMS EN LA MOCHILA:\n")
            selected_items = [i for i in range(problem_data['n_items']) if ga.best_solution[i] == 1]
            f.write(f"  Índices: {selected_items}\n\n")
            
            f.write("VECTOR SOLUCIÓN:\n")
            f.write(f"  {ga.best_solution}\n\n")
            
            f.write("EVOLUCIÓN DEL ALGORITMO:\n")
            f.write(f"  Generaciones totales: {len(ga.history['best_fitness'])}\n")
            f.write(f"  Mejor fitness inicial: {ga.history['best_fitness'][0]:.2f}\n")
            f.write(f"  Mejor fitness final: {ga.history['best_fitness'][-1]:.2f}\n")
            f.write(f"  Mejora total: {ga.history['best_fitness'][-1] - ga.history['best_fitness'][0]:.2f}\n")
        
        print(f"\n✓ Resultados guardados en: {output_file}")
    
    print("\n" + "=" * 70)
    print("EJECUCIÓN FINALIZADA")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()
