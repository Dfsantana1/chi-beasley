"""
Script para validar la calidad de las soluciones
Analiza si el algoritmo está encontrando el óptimo o cerca de él
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from chu_beasley_ga import ChuBeasleyGA, load_problem_from_file
import time


def calcular_cota_superior(problem_data):
    """
    Calcula una cota superior relajada del problema.
    Usa un enfoque greedy basado en ratio valor/peso.
    """
    n = problem_data['n_items']
    
    # Calcular ratio valor/peso promedio
    ratios = []
    for i in range(n):
        peso_total = problem_data['weights_constraint1'][i] + problem_data['weights_constraint2'][i]
        if peso_total > 0:
            ratio = problem_data['costs'][i] / peso_total
        else:
            ratio = float('inf')
        ratios.append((i, ratio, problem_data['costs'][i]))
    
    # Ordenar por ratio descendente
    ratios.sort(key=lambda x: x[1], reverse=True)
    
    # Intentar agregar ítems hasta llenar capacidad
    solucion = [0] * n
    peso1_actual = 0
    peso2_actual = 0
    valor_total = 0
    
    for idx, _, valor in ratios:
        w1 = problem_data['weights_constraint1'][idx]
        w2 = problem_data['weights_constraint2'][idx]
        
        if (peso1_actual + w1 <= problem_data['capacity_constraint1'] and
            peso2_actual + w2 <= problem_data['capacity_constraint2']):
            solucion[idx] = 1
            peso1_actual += w1
            peso2_actual += w2
            valor_total += valor
    
    return valor_total, solucion


def busqueda_exhaustiva_pequena(problem_data, max_items=20):
    """
    Búsqueda exhaustiva para problemas pequeños (solo para validación).
    ADVERTENCIA: Complejidad O(2^n), solo usar con n <= 20
    """
    if problem_data['n_items'] > max_items:
        return None, None
    
    print(f"  Realizando búsqueda exhaustiva (2^{problem_data['n_items']} = {2**problem_data['n_items']:,} combinaciones)...")
    
    n = problem_data['n_items']
    mejor_fitness = float('-inf')
    mejor_solucion = None
    soluciones_factibles = 0
    
    # Probar todas las combinaciones
    for i in range(2**n):
        # Convertir número a binario (solución)
        solucion = [(i >> j) & 1 for j in range(n)]
        
        # Calcular pesos
        peso1 = sum(solucion[j] * problem_data['weights_constraint1'][j] for j in range(n))
        peso2 = sum(solucion[j] * problem_data['weights_constraint2'][j] for j in range(n))
        
        # Verificar factibilidad
        if (peso1 <= problem_data['capacity_constraint1'] and
            peso2 <= problem_data['capacity_constraint2']):
            soluciones_factibles += 1
            
            # Calcular fitness
            fitness = sum(solucion[j] * problem_data['costs'][j] for j in range(n))
            
            if fitness > mejor_fitness:
                mejor_fitness = fitness
                mejor_solucion = solucion
    
    print(f"  ✓ Exploradas {2**n} combinaciones")
    print(f"  ✓ Soluciones factibles encontradas: {soluciones_factibles}")
    
    return mejor_fitness, mejor_solucion


def analizar_convergencia(problem_data, config, num_ejecuciones=10):
    """Analiza la convergencia del algoritmo."""
    fitness_alcanzados = []
    generaciones_convergencia = []
    
    for i in range(num_ejecuciones):
        config_completa = {
            'n_items': problem_data['n_items'],
            'costs': problem_data['costs'],
            'weights_constraint1': problem_data['weights_constraint1'],
            'weights_constraint2': problem_data['weights_constraint2'],
            'capacity_constraint1': problem_data['capacity_constraint1'],
            'capacity_constraint2': problem_data['capacity_constraint2'],
            **config
        }
        
        ga = ChuBeasleyGA(config_completa)
        
        import io
        old_stdout = sys.stdout
        sys.stdout = io.StringIO()
        ga.run()
        sys.stdout = old_stdout
        
        if ga.best_solution and ga.is_feasible(ga.best_solution):
            fitness_alcanzados.append(ga.best_fitness)
            # Encontrar en qué generación alcanzó el mejor fitness
            gen = next((i for i, f in enumerate(ga.history['best_fitness']) 
                       if f == ga.best_fitness), 0)
            generaciones_convergencia.append(gen)
    
    return fitness_alcanzados, generaciones_convergencia


def main():
    print("\n" + "="*80)
    print("  VALIDACIÓN DE CALIDAD DE SOLUCIONES")
    print("  Análisis de optimalidad y convergencia")
    print("="*80)
    
    # Cargar problema
    print("\nCargando problema de 20 ítems...")
    problem_data = load_problem_from_file('../datos/problema_20_items.json')
    print(f"✓ Problema cargado: {problem_data['n_items']} ítems\n")
    
    # 1. Calcular cota superior (heurística greedy)
    print("="*80)
    print("1. COTA SUPERIOR (Heurística Greedy)")
    print("="*80)
    cota_superior, solucion_greedy = calcular_cota_superior(problem_data)
    print(f"  Valor greedy: {cota_superior:.2f}")
    print(f"  Nota: Esta es una cota superior aproximada, no necesariamente óptima")
    
    # 2. Búsqueda exhaustiva (solo para n=20)
    print("\n" + "="*80)
    print("2. SOLUCIÓN ÓPTIMA (Búsqueda Exhaustiva)")
    print("="*80)
    
    start = time.time()
    optimo, solucion_optima = busqueda_exhaustiva_pequena(problem_data)
    tiempo_exhaustivo = time.time() - start
    
    if optimo is not None:
        print(f"  ✅ Óptimo encontrado: {optimo:.2f}")
        print(f"  ⏱️  Tiempo de búsqueda exhaustiva: {tiempo_exhaustivo:.2f}s")
        items_optimos = sum(solucion_optima)
        print(f"  📦 Ítems en solución óptima: {items_optimos}")
        
        # Verificar capacidades usadas
        peso1_opt = sum(solucion_optima[i] * problem_data['weights_constraint1'][i] 
                       for i in range(problem_data['n_items']))
        peso2_opt = sum(solucion_optima[i] * problem_data['weights_constraint2'][i] 
                       for i in range(problem_data['n_items']))
        print(f"  📊 Uso restricción 1: {peso1_opt}/{problem_data['capacity_constraint1']} ({peso1_opt/problem_data['capacity_constraint1']*100:.1f}%)")
        print(f"  📊 Uso restricción 2: {peso2_opt}/{problem_data['capacity_constraint2']} ({peso2_opt/problem_data['capacity_constraint2']*100:.1f}%)")
    else:
        print("  ⚠️  Problema demasiado grande para búsqueda exhaustiva")
        optimo = cota_superior  # Usar cota como referencia
    
    # 3. Resultado del AG
    print("\n" + "="*80)
    print("3. RESULTADO DEL ALGORITMO GENÉTICO")
    print("="*80)
    
    config = {
        'population_size': 30,
        'max_generations': 200,
        'tournament_size': 3,
        'infeasible_ratio': 0.05,
        'improvement_iterations': 10,
        'use_probabilistic_tournament': False,
    }
    
    print("  Ejecutando 10 veces para analizar consistencia...")
    fitness_resultados, generaciones = analizar_convergencia(problem_data, config, 10)
    
    if fitness_resultados:
        fitness_prom = sum(fitness_resultados) / len(fitness_resultados)
        fitness_max = max(fitness_resultados)
        fitness_min = min(fitness_resultados)
        gen_prom = sum(generaciones) / len(generaciones)
        
        print(f"\n  📊 Fitness promedio: {fitness_prom:.2f}")
        print(f"  📈 Fitness máximo alcanzado: {fitness_max:.2f}")
        print(f"  📉 Fitness mínimo alcanzado: {fitness_min:.2f}")
        print(f"  🎯 Desviación estándar: {(sum((f - fitness_prom)**2 for f in fitness_resultados) / len(fitness_resultados))**0.5:.2f}")
        print(f"  ⏱️  Generación promedio de convergencia: {gen_prom:.1f}")
        print(f"  ✅ Veces que alcanzó el óptimo: {sum(1 for f in fitness_resultados if abs(f - optimo) < 0.01)}/10")
        
        # 4. Análisis de optimalidad
        print("\n" + "="*80)
        print("4. ANÁLISIS DE OPTIMALIDAD")
        print("="*80)
        
        gap = ((optimo - fitness_prom) / optimo) * 100
        
        print(f"\n  🎯 Óptimo teórico: {optimo:.2f}")
        print(f"  📊 Promedio AG: {fitness_prom:.2f}")
        print(f"  📉 GAP de optimalidad: {gap:.2f}%")
        
        if abs(gap) < 0.01:
            print(f"\n  ✅ ¡EXCELENTE! El AG encuentra el óptimo consistentemente")
            print(f"     GAP prácticamente 0% - Solución óptima garantizada")
        elif gap < 1:
            print(f"\n  ✅ MUY BUENO! El AG está dentro del 1% del óptimo")
            print(f"     Calidad de solución: {100-gap:.2f}% del óptimo")
        elif gap < 5:
            print(f"\n  ✅ BUENO! El AG está dentro del 5% del óptimo")
            print(f"     Calidad de solución: {100-gap:.2f}% del óptimo")
        else:
            print(f"\n  ⚠️  El AG podría mejorarse")
            print(f"     Considerar aumentar generaciones o población")
        
        # Consistencia
        variabilidad = ((fitness_max - fitness_min) / fitness_prom) * 100
        print(f"\n  📊 Consistencia del algoritmo:")
        print(f"     Variabilidad: {variabilidad:.2f}%")
        
        if variabilidad < 1:
            print(f"     ✅ EXCELENTE consistencia - Resultados muy estables")
        elif variabilidad < 5:
            print(f"     ✅ BUENA consistencia - Resultados estables")
        else:
            print(f"     ⚠️  Variabilidad moderada - Considerar más generaciones")
        
        # Velocidad de convergencia
        print(f"\n  ⚡ Velocidad de convergencia:")
        print(f"     Converge en promedio en generación {gen_prom:.1f}/{config['max_generations']}")
        porcentaje_gen = (gen_prom / config['max_generations']) * 100
        
        if porcentaje_gen < 10:
            print(f"     ✅ EXCELENTE - Converge muy rápido ({porcentaje_gen:.1f}% de las generaciones)")
        elif porcentaje_gen < 25:
            print(f"     ✅ BUENO - Converge rápido ({porcentaje_gen:.1f}% de las generaciones)")
        elif porcentaje_gen < 50:
            print(f"     ✅ ACEPTABLE - Converge a mitad ({porcentaje_gen:.1f}% de las generaciones)")
        else:
            print(f"     ⚠️  Convergencia lenta ({porcentaje_gen:.1f}% de las generaciones)")
    
    # Resumen final
    print("\n" + "="*80)
    print("RESUMEN Y CONCLUSIONES")
    print("="*80)
    
    if optimo is not None and fitness_resultados:
        if abs(fitness_prom - optimo) < 0.01:
            print("\n✅ VALIDACIÓN EXITOSA:")
            print("   • El algoritmo encuentra la solución ÓPTIMA")
            print("   • Convergencia rápida y consistente")
            print("   • No se requieren ajustes")
            print("\n🏆 EL ALGORITMO ESTÁ CORRECTAMENTE IMPLEMENTADO Y OPTIMIZADO")
        elif gap < 1:
            print("\n✅ VALIDACIÓN EXITOSA:")
            print(f"   • El algoritmo está dentro del 1% del óptimo")
            print(f"   • Calidad excelente: {100-gap:.2f}% del óptimo")
            print("   • Configuración adecuada")
        else:
            print("\n⚠️  VALIDACIÓN CON OBSERVACIONES:")
            print(f"   • GAP del {gap:.2f}% respecto al óptimo")
            print("   • Considerar ajustes en parámetros")
    
    print("\n" + "="*80 + "\n")


if __name__ == "__main__":
    main()
