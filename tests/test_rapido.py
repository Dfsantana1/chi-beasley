"""
Script de prueba rápida del algoritmo con el problema de 20 ítems
"""

from chu_beasley_ga import ChuBeasleyGA, load_problem_from_file


def quick_test():
    """
    Ejecuta una prueba rápida con el problema de 20 ítems.
    """
    print("\n" + "=" * 70)
    print("  PRUEBA RÁPIDA - Algoritmo de Chu-Beasley")
    print("  Problema de 20 ítems")
    print("=" * 70 + "\n")
    
    # Cargar problema
    problem_data = load_problem_from_file('problema_20_items.json')
    
    # Configuración básica para prueba rápida
    config = {
        'n_items': problem_data['n_items'],
        'costs': problem_data['costs'],
        'weights_constraint1': problem_data['weights_constraint1'],
        'weights_constraint2': problem_data['weights_constraint2'],
        'capacity_constraint1': problem_data['capacity_constraint1'],
        'capacity_constraint2': problem_data['capacity_constraint2'],
        'population_size': 30,
        'max_generations': 200,
        'tournament_size': 3,
        'infeasible_ratio': 0.05,
        'improvement_iterations': 10,
        'use_probabilistic_tournament': False,
    }
    
    # Ejecutar algoritmo
    ga = ChuBeasleyGA(config)
    ga.run()
    
    # Mostrar información adicional
    if ga.best_solution:
        print("\n" + "=" * 70)
        print("ANÁLISIS DETALLADO DE LA MEJOR SOLUCIÓN")
        print("=" * 70)
        
        selected_items = [i for i in range(problem_data['n_items']) if ga.best_solution[i] == 1]
        
        print(f"\nÍtems seleccionados ({len(selected_items)}):")
        print("-" * 70)
        print(f"{'Ítem':<6} {'Costo':<8} {'Peso 1':<10} {'Peso 2':<10}")
        print("-" * 70)
        
        total_cost = 0
        total_weight1 = 0
        total_weight2 = 0
        
        for idx in selected_items:
            cost = problem_data['costs'][idx]
            w1 = problem_data['weights_constraint1'][idx]
            w2 = problem_data['weights_constraint2'][idx]
            
            print(f"{idx:<6} {cost:<8} {w1:<10} {w2:<10}")
            
            total_cost += cost
            total_weight1 += w1
            total_weight2 += w2
        
        print("-" * 70)
        print(f"{'TOTAL':<6} {total_cost:<8} {total_weight1:<10} {total_weight2:<10}")
        print("-" * 70)
        
        print(f"\nCapacidades:")
        print(f"  Restricción 1: {total_weight1} / {problem_data['capacity_constraint1']} "
              f"({total_weight1/problem_data['capacity_constraint1']*100:.1f}% usado)")
        print(f"  Restricción 2: {total_weight2} / {problem_data['capacity_constraint2']} "
              f"({total_weight2/problem_data['capacity_constraint2']*100:.1f}% usado)")
        
        print(f"\nEficiencia:")
        total_capacity = problem_data['capacity_constraint1'] + problem_data['capacity_constraint2']
        total_used = total_weight1 + total_weight2
        print(f"  Uso total de capacidad: {total_used} / {total_capacity} "
              f"({total_used/total_capacity*100:.1f}%)")
        print(f"  Ratio valor/peso: {total_cost/max(total_used, 1):.2f}")


if __name__ == "__main__":
    quick_test()
