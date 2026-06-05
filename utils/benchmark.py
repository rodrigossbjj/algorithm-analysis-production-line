import time
import csv
import os
from algorithms.greedy import solve_greedy
from algorithms.brute_force import solve_brute_force
from algorithms.dp import solve_dp
from utils.generator import generate_instance

def run_benchmark_small(min_n=2, max_n=18, step=2, reps=10, seed_base=42, output_csv=None):
    """
    Executa o benchmark para n pequeno (inclui Força Bruta, DP e Guloso).
    Valida se DP e Força Bruta produzem exatamente o mesmo resultado ótimo.
    Salva os resultados em um arquivo CSV se 'output_csv' for fornecido.
    
    Retorna:
    list: Lista de dicionários contendo os resultados individuais.
    """
    results = []
    
    # Criar cabeçalhos para o CSV se necessário
    if output_csv:
        os.makedirs(os.path.dirname(output_csv), exist_ok=True)
        csv_file = open(output_csv, 'w', newline='', encoding='utf-8')
        csv_writer = csv.writer(csv_file)
        csv_writer.writerow(['n', 'rep', 't_bf', 't_dp', 't_greedy', 'cost_bf', 'cost_dp', 'cost_greedy'])
    else:
        csv_file = None
        csv_writer = None
        
    print("Iniciando benchmark para n pequeno (Força Bruta, DP, Guloso)...")
    for n in range(min_n, max_n + 1, step):
        print(f"  Tamanho n = {n}...")
        for rep in range(reps):
            seed = seed_base + n * 100 + rep
            instance = generate_instance(n, seed=seed)
            a, t, e, x = instance['a'], instance['t'], instance['e'], instance['x']
            
            # Força Bruta
            t0 = time.perf_counter_ns()
            bf_cost, bf_path = solve_brute_force(a, t, e, x)
            t_bf = (time.perf_counter_ns() - t0) / 1e9  # Converter para segundos
            
            # Programação Dinâmica
            t0 = time.perf_counter_ns()
            dp_cost, dp_path = solve_dp(a, t, e, x)
            t_dp = (time.perf_counter_ns() - t0) / 1e9
            
            # Guloso
            t0 = time.perf_counter_ns()
            greedy_cost, greedy_path = solve_greedy(a, t, e, x)
            t_greedy = (time.perf_counter_ns() - t0) / 1e9
            
            # Verificação de corretude
            if bf_cost != dp_cost:
                if csv_file:
                    csv_file.close()
                raise ValueError(
                    f"ERRO DE CORRETUDE: Diferença detectada no tamanho {n}, repetição {rep}.\n"
                    f"Custo Força Bruta: {bf_cost}, Custo DP: {dp_cost}\n"
                    f"Instância: a={a}, t={t}, e={e}, x={x}"
                )
                
            row = [n, rep, t_bf, t_dp, t_greedy, bf_cost, dp_cost, greedy_cost]
            if csv_writer:
                csv_writer.writerow(row)
                
            results.append({
                'n': n,
                'rep': rep,
                't_bf': t_bf,
                't_dp': t_dp,
                't_greedy': t_greedy,
                'cost_bf': bf_cost,
                'cost_dp': dp_cost,
                'cost_greedy': greedy_cost
            })
            
    if csv_file:
        csv_file.close()
        print(f"Resultados pequenos salvos em: {output_csv}")
        
    return results

def run_benchmark_large(sizes=None, reps=10, seed_base=42, output_csv=None):
    """
    Executa o benchmark para n grande (apenas DP e Guloso).
    Valida se o custo da DP é sempre menor ou igual ao custo do Guloso.
    Salva os resultados em um arquivo CSV se 'output_csv' for fornecido.
    
    Retorna:
    list: Lista de dicionários contendo os resultados individuais.
    """
    if sizes is None:
        sizes = list(range(10, 2010, 20))  # 100 tamanhos
        
    results = []
    
    if output_csv:
        os.makedirs(os.path.dirname(output_csv), exist_ok=True)
        csv_file = open(output_csv, 'w', newline='', encoding='utf-8')
        csv_writer = csv.writer(csv_file)
        csv_writer.writerow(['n', 'rep', 't_dp', 't_greedy', 'cost_dp', 'cost_greedy'])
    else:
        csv_file = None
        csv_writer = None
        
    print("Iniciando benchmark para n grande (DP vs Guloso)...")
    for n in sizes:
        # Apenas um print ocasional para não sobrecarregar o console
        if n % 200 == 0 or n == sizes[0] or n == sizes[-1]:
            print(f"  Tamanho n = {n}...")
            
        for rep in range(reps):
            seed = seed_base + n * 100 + rep
            instance = generate_instance(n, seed=seed)
            a, t, e, x = instance['a'], instance['t'], instance['e'], instance['x']
            
            # Programação Dinâmica
            t0 = time.perf_counter_ns()
            dp_cost, dp_path = solve_dp(a, t, e, x)
            t_dp = (time.perf_counter_ns() - t0) / 1e9
            
            # Guloso
            t0 = time.perf_counter_ns()
            greedy_cost, greedy_path = solve_greedy(a, t, e, x)
            t_greedy = (time.perf_counter_ns() - t0) / 1e9
            
            # Verificação de consistência: DP (ótimo) deve ser sempre melhor ou igual ao Guloso
            if dp_cost > greedy_cost:
                if csv_file:
                    csv_file.close()
                raise ValueError(
                    f"ERRO DE CONSISTÊNCIA: DP (ótimo) retornou custo maior que o Guloso no tamanho {n}.\n"
                    f"Custo DP: {dp_cost}, Custo Guloso: {greedy_cost}\n"
                    f"Instância: a={a}, t={t}, e={e}, x={x}"
                )
                
            row = [n, rep, t_dp, t_greedy, dp_cost, greedy_cost]
            if csv_writer:
                csv_writer.writerow(row)
                
            results.append({
                'n': n,
                'rep': rep,
                't_dp': t_dp,
                't_greedy': t_greedy,
                'cost_dp': dp_cost,
                'cost_greedy': greedy_cost
            })
            
    if csv_file:
        csv_file.close()
        print(f"Resultados grandes salvos em: {output_csv}")
        
    return results
