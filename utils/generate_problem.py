"""
Generador de problemas de mochila binaria con múltiples restricciones
"""

import random
import json


def generate_knapsack_problem(n_items: int, seed: int = 42) -> dict:
    """
    Genera un problema de mochila binaria con dos restricciones.
    
    Args:
        n_items: Número de ítems en el problema
        seed: Semilla para reproducibilidad
        
    Returns:
        Diccionario con el problema generado
    """
    random.seed(seed)
    
    # Generar costos aleatorios (valores a maximizar) entre 1 y 50
    costs = [random.randint(1, 50) for _ in range(n_items)]
    
    # Generar pesos para la primera restricción (volumen principal)
    weights_constraint1 = [random.randint(1, 30) for _ in range(n_items)]
    
    # Generar pesos para la segunda restricción (volumen secundario)
    # Algunos ítems pueden tener peso 0 en esta restricción
    weights_constraint2 = []
    for i in range(n_items):
        if random.random() < 0.6:  # 60% de probabilidad de tener peso > 0
            weights_constraint2.append(random.randint(1, 25))
        else:
            weights_constraint2.append(0)
    
    # Calcular capacidades como un porcentaje del peso total
    total_weight1 = sum(weights_constraint1)
    total_weight2 = sum(weights_constraint2)
    
    # Capacidad 1: aproximadamente 40-50% del peso total
    capacity_constraint1 = int(total_weight1 * random.uniform(0.40, 0.50))
    
    # Capacidad 2: aproximadamente 35-45% del peso total
    capacity_constraint2 = int(total_weight2 * random.uniform(0.35, 0.45))
    
    problem = {
        "problem_name": f"Problema de la Mochila - {n_items} Items",
        "n_items": n_items,
        "costs": costs,
        "weights_constraint1": weights_constraint1,
        "weights_constraint2": weights_constraint2,
        "capacity_constraint1": capacity_constraint1,
        "capacity_constraint2": capacity_constraint2,
        "description": f"Problema con {n_items} productos y dos restricciones de capacidad (volumen). "
                      f"Los costos representan la función objetivo a maximizar. "
                      f"Las restricciones son: suma de weights_constraint1 <= {capacity_constraint1} "
                      f"y suma de weights_constraint2 <= {capacity_constraint2}."
    }
    
    return problem


if __name__ == "__main__":
    # Generar problema con 180 ítems (entre 150 y 200)
    n_items = 180
    problem = generate_knapsack_problem(n_items)
    
    # Guardar en archivo
    filename = f"problema_{n_items}_items.json"
    with open(filename, 'w') as f:
        json.dump(problem, f, indent=2)
    
    print(f"Problema generado con {n_items} ítems")
    print(f"Capacidad restricción 1: {problem['capacity_constraint1']}")
    print(f"Capacidad restricción 2: {problem['capacity_constraint2']}")
    print(f"Guardado en: {filename}")
    
    # Estadísticas
    print(f"\nEstadísticas:")
    print(f"  Costo promedio: {sum(problem['costs']) / len(problem['costs']):.2f}")
    print(f"  Peso promedio (restricción 1): {sum(problem['weights_constraint1']) / len(problem['weights_constraint1']):.2f}")
    print(f"  Peso promedio (restricción 2): {sum(problem['weights_constraint2']) / len(problem['weights_constraint2']):.2f}")
    print(f"  Items con peso > 0 en restricción 2: {sum(1 for w in problem['weights_constraint2'] if w > 0)}")
