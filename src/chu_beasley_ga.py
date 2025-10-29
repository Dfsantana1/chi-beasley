"""
Algoritmo Genético de Chu-Beasley para el Problema de la Mochila Binaria
Implementación sin bibliotecas especializadas
"""

import random
import json
from typing import List, Tuple, Dict


class ChuBeasleyGA:
    """
    Implementación del Algoritmo Genético de Chu-Beasley para problemas
    de mochila binaria con múltiples restricciones.
    """
    
    def __init__(self, config: Dict):
        """
        Inicializa el AG con los parámetros configurables.
        
        Args:
            config: Diccionario con parámetros del algoritmo
        """
        # Parámetros del problema
        self.n_items = config['n_items']
        self.costs = config['costs']  # Función objetivo a maximizar
        self.weights_constraint1 = config['weights_constraint1']  # Primera restricción (volumen)
        self.weights_constraint2 = config['weights_constraint2']  # Segunda restricción
        self.capacity_constraint1 = config['capacity_constraint1']
        self.capacity_constraint2 = config['capacity_constraint2']
        
        # Parámetros del AG
        self.population_size = config.get('population_size', 50)
        self.max_generations = config.get('max_generations', 1000)
        self.tournament_size = config.get('tournament_size', 3)
        self.tournament_prob = config.get('tournament_prob', 0.8)  # Para torneo probabilístico
        self.infeasible_ratio = config.get('infeasible_ratio', 0.05)  # 3-6% de infactibles
        self.use_probabilistic_tournament = config.get('use_probabilistic_tournament', False)
        self.improvement_iterations = config.get('improvement_iterations', 10)
        
        # Población
        self.population = []
        self.best_solution = None
        self.best_fitness = float('-inf')
        self.generation = 0
        
        # Estadísticas
        self.history = {
            'best_fitness': [],
            'avg_fitness': [],
            'feasible_ratio': []
        }
    
    def is_feasible(self, individual: List[int]) -> bool:
        """
        Verifica si un individuo es factible (cumple con las restricciones).
        
        Args:
            individual: Lista binaria representando la solución
            
        Returns:
            True si es factible, False en caso contrario
        """
        weight1 = sum(individual[i] * self.weights_constraint1[i] for i in range(self.n_items))
        weight2 = sum(individual[i] * self.weights_constraint2[i] for i in range(self.n_items))
        
        return weight1 <= self.capacity_constraint1 and weight2 <= self.capacity_constraint2
    
    def evaluate_fitness(self, individual: List[int]) -> float:
        """
        Calcula la función objetivo (fitness) de un individuo.
        Si es infactible, retorna un valor penalizado.
        
        Args:
            individual: Lista binaria representando la solución
            
        Returns:
            Valor de fitness
        """
        fitness = sum(individual[i] * self.costs[i] for i in range(self.n_items))
        
        if not self.is_feasible(individual):
            # Penalización para soluciones infactibles
            weight1 = sum(individual[i] * self.weights_constraint1[i] for i in range(self.n_items))
            weight2 = sum(individual[i] * self.weights_constraint2[i] for i in range(self.n_items))
            
            excess1 = max(0, weight1 - self.capacity_constraint1)
            excess2 = max(0, weight2 - self.capacity_constraint2)
            
            # Penalización proporcional al exceso
            penalty = (excess1 + excess2) * max(self.costs)
            fitness = fitness - penalty
        
        return fitness
    
    def generate_initial_population(self):
        """
        Genera la población inicial con un porcentaje de individuos infactibles (3-6%).
        """
        self.population = []
        target_infeasible = int(self.population_size * self.infeasible_ratio)
        
        # Generar individuos factibles
        while len(self.population) < self.population_size - target_infeasible:
            individual = [random.randint(0, 1) for _ in range(self.n_items)]
            if self.is_feasible(individual):
                self.population.append(individual)
        
        # Generar individuos infactibles
        infeasible_count = 0
        attempts = 0
        max_attempts = self.population_size * 10
        
        while infeasible_count < target_infeasible and attempts < max_attempts:
            individual = [random.randint(0, 1) for _ in range(self.n_items)]
            if not self.is_feasible(individual):
                self.population.append(individual)
                infeasible_count += 1
            attempts += 1
        
        # Si no se lograron suficientes infactibles, completar con factibles
        while len(self.population) < self.population_size:
            individual = [random.randint(0, 1) for _ in range(self.n_items)]
            if self.is_feasible(individual):
                self.population.append(individual)
        
        print(f"Población inicial generada: {len(self.population)} individuos")
        feasible_count = sum(1 for ind in self.population if self.is_feasible(ind))
        print(f"Factibles: {feasible_count}, Infactibles: {len(self.population) - feasible_count}")
    
    def tournament_selection(self, exclude_indices: List[int] = None) -> int:
        """
        Selección por torneo sin reemplazo.
        
        Args:
            exclude_indices: Lista de índices a excluir de la selección
            
        Returns:
            Índice del individuo seleccionado
        """
        if exclude_indices is None:
            exclude_indices = []
        
        # Crear pool de candidatos (sin los excluidos)
        candidates = [i for i in range(len(self.population)) if i not in exclude_indices]
        
        if len(candidates) < self.tournament_size:
            return random.choice(candidates)
        
        # Seleccionar participantes del torneo aleatoriamente
        tournament_indices = random.sample(candidates, self.tournament_size)
        
        if self.use_probabilistic_tournament:
            # Torneo probabilístico
            # Ordenar por fitness (descendente)
            tournament_indices.sort(key=lambda i: self.evaluate_fitness(self.population[i]), reverse=True)
            
            for idx in tournament_indices:
                if random.random() < self.tournament_prob:
                    return idx
            
            # Si ninguno fue seleccionado, retornar el mejor
            return tournament_indices[0]
        else:
            # Torneo determinista: retornar el mejor del torneo
            best_idx = max(tournament_indices, key=lambda i: self.evaluate_fitness(self.population[i]))
            return best_idx
    
    def uniform_crossover(self, parent1: List[int], parent2: List[int]) -> List[int]:
        """
        Cruce uniforme: cada gen tiene 50% de probabilidad de venir de cada padre.
        
        Args:
            parent1: Primer padre
            parent2: Segundo padre
            
        Returns:
            Hijo resultante del cruce
        """
        child = []
        for i in range(self.n_items):
            if random.random() < 0.5:
                child.append(parent1[i])
            else:
                child.append(parent2[i])
        
        return child
    
    def mutation_2_points(self, individual: List[int]) -> List[int]:
        """
        Mutación en 2 puntos: se seleccionan aleatoriamente 2 genes y se invierten.
        
        Args:
            individual: Individuo a mutar
            
        Returns:
            Individuo mutado
        """
        mutated = individual.copy()
        
        # Seleccionar 2 posiciones aleatorias diferentes
        positions = random.sample(range(self.n_items), 2)
        
        # Invertir los valores en esas posiciones
        for pos in positions:
            mutated[pos] = 1 - mutated[pos]
        
        return mutated
    
    def improvement(self, individual: List[int]) -> List[int]:
        """
        Operador de mejora local: intenta mejorar la solución mediante movimientos locales.
        Si es infactible, intenta hacerla factible. Si es factible, intenta mejorarla.
        
        Args:
            individual: Individuo a mejorar
            
        Returns:
            Individuo mejorado
        """
        improved = individual.copy()
        current_fitness = self.evaluate_fitness(improved)
        is_feasible_now = self.is_feasible(improved)
        
        for _ in range(self.improvement_iterations):
            if not is_feasible_now:
                # Si es infactible, intentar hacerlo factible removiendo ítems
                improved = self._repair_infeasible(improved)
                is_feasible_now = self.is_feasible(improved)
            else:
                # Si es factible, intentar mejorarlo
                improved_candidate = self._local_improvement(improved)
                candidate_fitness = self.evaluate_fitness(improved_candidate)
                
                if candidate_fitness > current_fitness and self.is_feasible(improved_candidate):
                    improved = improved_candidate
                    current_fitness = candidate_fitness
        
        return improved
    
    def _repair_infeasible(self, individual: List[int]) -> List[int]:
        """
        Intenta reparar un individuo infactible eliminando ítems de menor valor.
        
        Args:
            individual: Individuo infactible
            
        Returns:
            Individuo reparado (puede seguir siendo infactible)
        """
        repaired = individual.copy()
        
        # Calcular ratio valor/peso para cada ítem seleccionado
        selected_items = [(i, self.costs[i] / (self.weights_constraint1[i] + self.weights_constraint2[i] + 1))
                         for i in range(self.n_items) if repaired[i] == 1]
        
        # Ordenar por ratio (ascendente) - eliminar los de menor ratio primero
        selected_items.sort(key=lambda x: x[1])
        
        # Eliminar ítems hasta que sea factible o no queden más
        for item_idx, _ in selected_items:
            if self.is_feasible(repaired):
                break
            repaired[item_idx] = 0
        
        return repaired
    
    def _local_improvement(self, individual: List[int]) -> List[int]:
        """
        Intenta mejorar un individuo factible mediante movimientos locales.
        
        Args:
            individual: Individuo factible
            
        Returns:
            Individuo mejorado
        """
        improved = individual.copy()
        current_fitness = self.evaluate_fitness(improved)
        
        # Intentar agregar ítems que no están seleccionados
        for i in range(self.n_items):
            if improved[i] == 0:
                improved[i] = 1
                if self.is_feasible(improved):
                    new_fitness = self.evaluate_fitness(improved)
                    if new_fitness > current_fitness:
                        return improved  # Retornar la primera mejora encontrada
                improved[i] = 0  # Revertir si no mejora o no es factible
        
        # Intentar intercambiar ítems
        selected = [i for i in range(self.n_items) if improved[i] == 1]
        not_selected = [i for i in range(self.n_items) if improved[i] == 0]
        
        for i in selected:
            for j in not_selected:
                # Intercambiar
                improved[i] = 0
                improved[j] = 1
                
                if self.is_feasible(improved):
                    new_fitness = self.evaluate_fitness(improved)
                    if new_fitness > current_fitness:
                        return improved
                
                # Revertir
                improved[i] = 1
                improved[j] = 0
        
        return improved
    
    def get_worst_individual_index(self) -> int:
        """
        Encuentra el índice del peor individuo de la población.
        
        Returns:
            Índice del peor individuo
        """
        return min(range(len(self.population)), 
                  key=lambda i: self.evaluate_fitness(self.population[i]))
    
    def generational_replacement(self, offspring: List[int]):
        """
        Sustitución generacional: reemplaza el peor individuo con el hijo.
        
        Args:
            offspring: Hijo a insertar en la población
        """
        worst_idx = self.get_worst_individual_index()
        self.population[worst_idx] = offspring
    
    def update_statistics(self):
        """
        Actualiza las estadísticas de la generación actual.
        """
        fitness_values = [self.evaluate_fitness(ind) for ind in self.population]
        feasible_individuals = [ind for ind in self.population if self.is_feasible(ind)]
        
        if feasible_individuals:
            feasible_fitness = [self.evaluate_fitness(ind) for ind in feasible_individuals]
            best_feasible_fitness = max(feasible_fitness)
            
            if best_feasible_fitness > self.best_fitness:
                self.best_fitness = best_feasible_fitness
                best_idx = fitness_values.index(best_feasible_fitness)
                self.best_solution = self.population[best_idx].copy()
        
        self.history['best_fitness'].append(self.best_fitness)
        self.history['avg_fitness'].append(sum(fitness_values) / len(fitness_values))
        self.history['feasible_ratio'].append(len(feasible_individuals) / len(self.population))
    
    def run(self):
        """
        Ejecuta el algoritmo genético de Chu-Beasley.
        """
        print("=" * 70)
        print("ALGORITMO GENÉTICO DE CHU-BEASLEY")
        print("=" * 70)
        print(f"Tamaño de población: {self.population_size}")
        print(f"Generaciones máximas: {self.max_generations}")
        print(f"Número de ítems: {self.n_items}")
        print(f"Capacidad restricción 1: {self.capacity_constraint1}")
        print(f"Capacidad restricción 2: {self.capacity_constraint2}")
        print("=" * 70)
        
        # Generar población inicial
        self.generate_initial_population()
        self.update_statistics()
        
        print(f"\nGeneración 0 - Mejor fitness: {self.best_fitness:.2f}")
        
        # Evolución
        for gen in range(1, self.max_generations + 1):
            self.generation = gen
            
            # Seleccionar 4 padres mediante torneo sin reemplazo
            selected_indices = []
            for _ in range(4):
                parent_idx = self.tournament_selection(exclude_indices=selected_indices)
                selected_indices.append(parent_idx)
            
            # Generar dos hijos
            parent1 = self.population[selected_indices[0]]
            parent2 = self.population[selected_indices[1]]
            parent3 = self.population[selected_indices[2]]
            parent4 = self.population[selected_indices[3]]
            
            # Primer hijo (padres 0 y 1)
            child1 = self.uniform_crossover(parent1, parent2)
            child1 = self.mutation_2_points(child1)
            child1 = self.improvement(child1)
            
            # Segundo hijo (padres 2 y 3)
            child2 = self.uniform_crossover(parent3, parent4)
            child2 = self.mutation_2_points(child2)
            child2 = self.improvement(child2)
            
            # Seleccionar el mejor hijo FACTIBLE
            child1_fitness = self.evaluate_fitness(child1) if self.is_feasible(child1) else float('-inf')
            child2_fitness = self.evaluate_fitness(child2) if self.is_feasible(child2) else float('-inf')
            
            # Si ambos son infactibles, elegir el de mejor fitness penalizado
            if child1_fitness == float('-inf') and child2_fitness == float('-inf'):
                child1_fitness = self.evaluate_fitness(child1)
                child2_fitness = self.evaluate_fitness(child2)
            
            # Elegir el mejor hijo
            best_child = child1 if child1_fitness >= child2_fitness else child2
            
            # Sustitución generacional
            self.generational_replacement(best_child)
            
            # Actualizar estadísticas
            self.update_statistics()
            
            # Imprimir progreso cada 50 generaciones
            if gen % 50 == 0 or gen == 1:
                feasible_count = sum(1 for ind in self.population if self.is_feasible(ind))
                print(f"Generación {gen} - Mejor fitness: {self.best_fitness:.2f} - "
                      f"Factibles: {feasible_count}/{self.population_size}")
        
        print("\n" + "=" * 70)
        print("ALGORITMO FINALIZADO")
        print("=" * 70)
        self.print_results()
    
    def print_results(self):
        """
        Imprime los resultados finales del algoritmo.
        """
        if self.best_solution is not None:
            print(f"\nMejor solución encontrada:")
            print(f"  Fitness (valor objetivo): {self.best_fitness:.2f}")
            
            weight1 = sum(self.best_solution[i] * self.weights_constraint1[i] 
                         for i in range(self.n_items))
            weight2 = sum(self.best_solution[i] * self.weights_constraint2[i] 
                         for i in range(self.n_items))
            
            print(f"  Peso restricción 1: {weight1:.2f} / {self.capacity_constraint1}")
            print(f"  Peso restricción 2: {weight2:.2f} / {self.capacity_constraint2}")
            print(f"  Ítems seleccionados: {sum(self.best_solution)} / {self.n_items}")
            print(f"  Es factible: {self.is_feasible(self.best_solution)}")
            
            # Mostrar ítems seleccionados
            selected_items = [i for i in range(self.n_items) if self.best_solution[i] == 1]
            print(f"\n  Ítems en la mochila: {selected_items}")
            
        else:
            print("\nNo se encontró ninguna solución factible.")


def load_problem_from_file(filename: str) -> Dict:
    """
    Carga un problema de mochila desde un archivo JSON.
    
    Args:
        filename: Ruta al archivo JSON
        
    Returns:
        Diccionario con los datos del problema
    """
    with open(filename, 'r') as f:
        data = json.load(f)
    
    return data


def save_problem_to_file(problem_data: Dict, filename: str):
    """
    Guarda un problema de mochila en un archivo JSON.
    
    Args:
        problem_data: Diccionario con los datos del problema
        filename: Ruta al archivo JSON
    """
    with open(filename, 'w') as f:
        json.dump(problem_data, f, indent=2)
    
    print(f"Problema guardado en: {filename}")


if __name__ == "__main__":
    # Este archivo debe ser importado desde main.py
    print("Este módulo debe ser ejecutado desde main.py")
