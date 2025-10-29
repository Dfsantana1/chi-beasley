"""
Script para determinar la configuración óptima del algoritmo de Chu-Beasley
mediante pruebas exhaustivas con diferentes parámetros
"""

import sys
import os

# Agregar el directorio src al path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from chu_beasley_ga import ChuBeasleyGA, load_problem_from_file
import time
import json


def ejecutar_prueba(problem_data, config, num_ejecuciones=3):
    """
    Ejecuta múltiples veces el AG con una configuración específica.
    
    Args:
        problem_data: Datos del problema
        config: Configuración del AG
        num_ejecuciones: Número de ejecuciones para promediar
        
    Returns:
        Diccionario con resultados promedio
    """
    resultados = []
    
    for i in range(num_ejecuciones):
        print(f"  Ejecución {i+1}/{num_ejecuciones}...", end=" ")
        
        config_completa = {
            'n_items': problem_data['n_items'],
            'costs': problem_data['costs'],
            'weights_constraint1': problem_data['weights_constraint1'],
            'weights_constraint2': problem_data['weights_constraint2'],
            'capacity_constraint1': problem_data['capacity_constraint1'],
            'capacity_constraint2': problem_data['capacity_constraint2'],
            **config
        }
        
        start_time = time.time()
        ga = ChuBeasleyGA(config_completa)
        
        # Ejecutar sin imprimir mensajes
        import sys
        import io
        old_stdout = sys.stdout
        sys.stdout = io.StringIO()
        
        ga.run()
        
        sys.stdout = old_stdout
        end_time = time.time()
        
        if ga.best_solution:
            resultados.append({
                'fitness': ga.best_fitness,
                'tiempo': end_time - start_time,
                'factible': ga.is_feasible(ga.best_solution),
                'items_seleccionados': sum(ga.best_solution),
                'generaciones': len(ga.history['best_fitness'])
            })
            print(f"Fitness: {ga.best_fitness:.2f}")
        else:
            print("Sin solución")
    
    # Calcular promedios
    if resultados:
        fitness_factibles = [r['fitness'] for r in resultados if r['factible']]
        
        return {
            'fitness_promedio': sum(r['fitness'] for r in resultados) / len(resultados),
            'fitness_mejor': max(r['fitness'] for r in resultados),
            'fitness_factible_promedio': sum(fitness_factibles) / len(fitness_factibles) if fitness_factibles else 0,
            'tiempo_promedio': sum(r['tiempo'] for r in resultados) / len(resultados),
            'factibles': sum(1 for r in resultados if r['factible']),
            'total_ejecuciones': len(resultados)
        }
    
    return None


def main():
    print("\n" + "="*80)
    print("  PRUEBAS DE CONFIGURACIÓN - Algoritmo de Chu-Beasley")
    print("  Determinación de parámetros óptimos")
    print("="*80 + "\n")
    
    # Cargar problema de 20 ítems para pruebas rápidas
    print("Cargando problema de prueba (20 ítems)...")
    problem_data = load_problem_from_file('../datos/problema_20_items.json')
    print(f"✓ Problema cargado: {problem_data['n_items']} ítems\n")
    
    # Definir configuraciones a probar
    configuraciones = [
        {
            'nombre': 'Config 1: Básica Pequeña',
            'params': {
                'population_size': 30,
                'max_generations': 200,
                'tournament_size': 3,
                'infeasible_ratio': 0.05,
                'improvement_iterations': 10,
                'use_probabilistic_tournament': False,
            }
        },
        {
            'nombre': 'Config 2: Población Media',
            'params': {
                'population_size': 50,
                'max_generations': 200,
                'tournament_size': 3,
                'infeasible_ratio': 0.05,
                'improvement_iterations': 10,
                'use_probabilistic_tournament': False,
            }
        },
        {
            'nombre': 'Config 3: Población Grande',
            'params': {
                'population_size': 100,
                'max_generations': 200,
                'tournament_size': 3,
                'infeasible_ratio': 0.05,
                'improvement_iterations': 10,
                'use_probabilistic_tournament': False,
            }
        },
        {
            'nombre': 'Config 4: Más Generaciones',
            'params': {
                'population_size': 50,
                'max_generations': 500,
                'tournament_size': 3,
                'infeasible_ratio': 0.05,
                'improvement_iterations': 10,
                'use_probabilistic_tournament': False,
            }
        },
        {
            'nombre': 'Config 5: Torneo Grande',
            'params': {
                'population_size': 50,
                'max_generations': 200,
                'tournament_size': 5,
                'infeasible_ratio': 0.05,
                'improvement_iterations': 10,
                'use_probabilistic_tournament': False,
            }
        },
        {
            'nombre': 'Config 6: Más Mejora Local',
            'params': {
                'population_size': 50,
                'max_generations': 200,
                'tournament_size': 3,
                'infeasible_ratio': 0.05,
                'improvement_iterations': 20,
                'use_probabilistic_tournament': False,
            }
        },
        {
            'nombre': 'Config 7: Torneo Probabilístico',
            'params': {
                'population_size': 50,
                'max_generations': 200,
                'tournament_size': 3,
                'infeasible_ratio': 0.05,
                'improvement_iterations': 10,
                'use_probabilistic_tournament': True,
                'tournament_prob': 0.8,
            }
        },
        {
            'nombre': 'Config 8: Más Infactibles',
            'params': {
                'population_size': 50,
                'max_generations': 200,
                'tournament_size': 3,
                'infeasible_ratio': 0.06,
                'improvement_iterations': 10,
                'use_probabilistic_tournament': False,
            }
        },
        {
            'nombre': 'Config 9: ÓPTIMA (Balanceada)',
            'params': {
                'population_size': 50,
                'max_generations': 300,
                'tournament_size': 4,
                'infeasible_ratio': 0.05,
                'improvement_iterations': 15,
                'use_probabilistic_tournament': False,
            }
        },
    ]
    
    resultados_totales = []
    
    # Ejecutar pruebas
    print("Iniciando pruebas (3 ejecuciones por configuración)...\n")
    print("="*80)
    
    for i, config in enumerate(configuraciones, 1):
        print(f"\n[{i}/{len(configuraciones)}] {config['nombre']}")
        print("-"*80)
        
        resultado = ejecutar_prueba(problem_data, config['params'], num_ejecuciones=3)
        
        if resultado:
            resultado['nombre'] = config['nombre']
            resultado['params'] = config['params']
            resultados_totales.append(resultado)
    
    # Análisis de resultados
    print("\n\n" + "="*80)
    print("ANÁLISIS DE RESULTADOS")
    print("="*80 + "\n")
    
    # Ordenar por fitness promedio factible
    resultados_totales.sort(key=lambda x: x['fitness_factible_promedio'], reverse=True)
    
    print(f"{'#':<4} {'Configuración':<35} {'Fitness':<12} {'Tiempo':<10} {'Fact.'}")
    print("-"*80)
    
    for i, r in enumerate(resultados_totales, 1):
        nombre_corto = r['nombre'].split(':')[1].strip()[:30] if ':' in r['nombre'] else r['nombre'][:30]
        factible_ratio = f"{r['factibles']}/{r['total_ejecuciones']}"
        
        print(f"{i:<4} {nombre_corto:<35} {r['fitness_factible_promedio']:<12.2f} "
              f"{r['tiempo_promedio']:<10.2f}s {factible_ratio}")
    
    # Mejor configuración
    mejor = resultados_totales[0]
    
    print("\n" + "="*80)
    print("🏆 CONFIGURACIÓN ÓPTIMA ENCONTRADA")
    print("="*80)
    print(f"\n{mejor['nombre']}")
    print(f"\nFitness promedio factible: {mejor['fitness_factible_promedio']:.2f}")
    print(f"Fitness mejor obtenido: {mejor['fitness_mejor']:.2f}")
    print(f"Tiempo promedio: {mejor['tiempo_promedio']:.2f} segundos")
    print(f"Soluciones factibles: {mejor['factibles']}/{mejor['total_ejecuciones']}")
    
    print(f"\nParámetros:")
    for key, value in mejor['params'].items():
        print(f"  - {key}: {value}")
    
    # Guardar resultados
    output_file = '../datos/resultados_pruebas_configuracion.json'
    with open(output_file, 'w') as f:
        json.dump({
            'fecha': time.strftime('%Y-%m-%d %H:%M:%S'),
            'problema': 'problema_20_items.json',
            'configuraciones_probadas': len(resultados_totales),
            'mejor_configuracion': mejor,
            'todos_resultados': resultados_totales
        }, f, indent=2)
    
    print(f"\n✓ Resultados detallados guardados en: {output_file}")
    
    # Recomendaciones
    print("\n" + "="*80)
    print("RECOMENDACIONES")
    print("="*80)
    
    print("\n📌 Para el problema de 20 ítems:")
    print(f"   Usar: población={mejor['params']['population_size']}, "
          f"generaciones={mejor['params']['max_generations']}, "
          f"torneo={mejor['params']['tournament_size']}")
    
    print("\n📌 Para el problema de 180 ítems (sustentación):")
    print(f"   Escalar: población={mejor['params']['population_size']*2}, "
          f"generaciones={mejor['params']['max_generations']*3}, "
          f"torneo={mejor['params']['tournament_size']}")
    print(f"   Mejora: {mejor['params']['improvement_iterations']*2} iteraciones")
    
    # Crear archivo de configuración recomendada
    config_recomendada = {
        'problema_20_items': mejor['params'],
        'problema_180_items': {
            'population_size': mejor['params']['population_size'] * 2,
            'max_generations': mejor['params']['max_generations'] * 3,
            'tournament_size': mejor['params']['tournament_size'],
            'infeasible_ratio': mejor['params']['infeasible_ratio'],
            'improvement_iterations': mejor['params']['improvement_iterations'] * 2,
            'use_probabilistic_tournament': mejor['params']['use_probabilistic_tournament'],
        }
    }
    
    with open('../datos/config_recomendada.json', 'w') as f:
        json.dump(config_recomendada, f, indent=2)
    
    print(f"\n✓ Configuración recomendada guardada en: config_recomendada.json")
    print("\n" + "="*80 + "\n")


if __name__ == "__main__":
    main()
