"""
Script para ejecutar experimentos con diferentes configuraciones
del algoritmo de Chu-Beasley
"""

from chu_beasley_ga import ChuBeasleyGA, load_problem_from_file
import time


def run_experiment(problem_file, config_name, config):
    """
    Ejecuta un experimento con una configuración específica.
    
    Args:
        problem_file: Archivo del problema
        config_name: Nombre de la configuración
        config: Diccionario con los parámetros
    
    Returns:
        Diccionario con los resultados
    """
    print(f"\n{'='*70}")
    print(f"EXPERIMENTO: {config_name}")
    print(f"{'='*70}")
    
    start_time = time.time()
    
    ga = ChuBeasleyGA(config)
    ga.run()
    
    end_time = time.time()
    execution_time = end_time - start_time
    
    results = {
        'config_name': config_name,
        'best_fitness': ga.best_fitness,
        'is_feasible': ga.is_feasible(ga.best_solution) if ga.best_solution else False,
        'items_selected': sum(ga.best_solution) if ga.best_solution else 0,
        'execution_time': execution_time,
        'generations': ga.generation,
        'final_feasible_ratio': ga.history['feasible_ratio'][-1] if ga.history['feasible_ratio'] else 0
    }
    
    return results


def main():
    """
    Ejecuta varios experimentos con diferentes configuraciones.
    """
    print("\n" + "="*70)
    print("  EXPERIMENTOS CON ALGORITMO DE CHU-BEASLEY")
    print("="*70)
    
    # Seleccionar problema
    PROBLEM_FILE = 'problema_20_items.json'
    
    print(f"\nCargando problema: {PROBLEM_FILE}")
    problem_data = load_problem_from_file(PROBLEM_FILE)
    print(f"✓ Problema cargado: {problem_data['n_items']} ítems\n")
    
    # Definir configuraciones a probar
    base_config = {
        'n_items': problem_data['n_items'],
        'costs': problem_data['costs'],
        'weights_constraint1': problem_data['weights_constraint1'],
        'weights_constraint2': problem_data['weights_constraint2'],
        'capacity_constraint1': problem_data['capacity_constraint1'],
        'capacity_constraint2': problem_data['capacity_constraint2'],
    }
    
    experiments = [
        {
            'name': 'Config 1: Básica (población pequeña)',
            'params': {
                **base_config,
                'population_size': 30,
                'max_generations': 200,
                'tournament_size': 3,
                'infeasible_ratio': 0.05,
                'improvement_iterations': 10,
                'use_probabilistic_tournament': False,
            }
        },
        {
            'name': 'Config 2: Población grande',
            'params': {
                **base_config,
                'population_size': 100,
                'max_generations': 200,
                'tournament_size': 3,
                'infeasible_ratio': 0.05,
                'improvement_iterations': 10,
                'use_probabilistic_tournament': False,
            }
        },
        {
            'name': 'Config 3: Torneo probabilístico',
            'params': {
                **base_config,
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
            'name': 'Config 4: Más mejora local',
            'params': {
                **base_config,
                'population_size': 50,
                'max_generations': 200,
                'tournament_size': 3,
                'infeasible_ratio': 0.05,
                'improvement_iterations': 20,
                'use_probabilistic_tournament': False,
            }
        },
        {
            'name': 'Config 5: Torneo más grande',
            'params': {
                **base_config,
                'population_size': 50,
                'max_generations': 200,
                'tournament_size': 5,
                'infeasible_ratio': 0.05,
                'improvement_iterations': 10,
                'use_probabilistic_tournament': False,
            }
        },
    ]
    
    # Ejecutar experimentos
    results = []
    
    for exp in experiments:
        result = run_experiment(PROBLEM_FILE, exp['name'], exp['params'])
        results.append(result)
        
        # Esperar un momento entre experimentos
        time.sleep(1)
    
    # Comparar resultados
    print("\n\n" + "="*70)
    print("COMPARACIÓN DE RESULTADOS")
    print("="*70)
    print(f"\n{'Configuración':<40} {'Fitness':<12} {'Fact.':<8} {'Ítems':<8} {'Tiempo':<10}")
    print("-"*70)
    
    for r in results:
        config_name = r['config_name'].split(':')[1].strip()[:35]
        feasible = 'SÍ' if r['is_feasible'] else 'NO'
        
        print(f"{config_name:<40} {r['best_fitness']:<12.2f} {feasible:<8} "
              f"{r['items_selected']:<8} {r['execution_time']:<10.2f}s")
    
    print("-"*70)
    
    # Encontrar mejor configuración
    best_result = max(results, key=lambda x: x['best_fitness'] if x['is_feasible'] else float('-inf'))
    
    print(f"\n✓ Mejor configuración: {best_result['config_name']}")
    print(f"  Fitness: {best_result['best_fitness']:.2f}")
    print(f"  Tiempo: {best_result['execution_time']:.2f}s")
    
    # Guardar resultados
    output_file = 'experimentos_resultados.txt'
    with open(output_file, 'w') as f:
        f.write("="*70 + "\n")
        f.write("RESULTADOS DE EXPERIMENTOS\n")
        f.write("="*70 + "\n\n")
        
        f.write(f"Problema: {PROBLEM_FILE}\n")
        f.write(f"Fecha: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        for i, r in enumerate(results, 1):
            f.write(f"\nEXPERIMENTO {i}: {r['config_name']}\n")
            f.write(f"  Fitness: {r['best_fitness']:.2f}\n")
            f.write(f"  Factible: {'SÍ' if r['is_feasible'] else 'NO'}\n")
            f.write(f"  Ítems seleccionados: {r['items_selected']}\n")
            f.write(f"  Tiempo de ejecución: {r['execution_time']:.2f}s\n")
            f.write(f"  Ratio de factibles final: {r['final_feasible_ratio']*100:.1f}%\n")
    
    print(f"\n✓ Resultados guardados en: {output_file}")
    print("\n" + "="*70)


if __name__ == "__main__":
    main()
