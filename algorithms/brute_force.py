def solve_brute_force(a, t, e, x):
    """
    Algoritmo de força bruta para o problema de Linha de Montagem.
    Explora todas as 2^n combinações de caminhos possíveis.
    Como sua complexidade é exponencial O(2^n), deve ser utilizado apenas
    para instâncias pequenas (n <= 20).
    
    Parâmetros:
    a (list): Matriz 2xn com os tempos de processamento em cada estação.
    t (list): Matriz 2x(n-1) com os tempos de transferência de uma linha para outra.
    e (list): Lista com os 2 tempos de entrada.
    x (list): Lista com os 2 tempos de saída.
    
    Retorna:
    tuple: (custo_total, caminho) onde o caminho é uma lista de índices das linhas (0 ou 1).
    """
    n = len(a[0])
    if n == 0:
        return 0, []
        
    best_cost = float('inf')
    best_path = []
    
    def backtrack(step, current_path, current_cost):
        nonlocal best_cost, best_path
        
        # Se ultrapassar o melhor custo atual, podemos podar (opcional, mas melhora eficiência)
        if current_cost >= best_cost:
            return
            
        if step == n:
            final_cost = current_cost + x[current_path[-1]]
            if final_cost < best_cost:
                best_cost = final_cost
                best_path = list(current_path)
            return
            
        # Caso 1: Ir para a linha 0 na estação 'step'
        cost_to_0 = a[0][step]
        if current_path[-1] != 0:
            cost_to_0 += t[1][step - 1]  # Transferência da linha 1 para a linha 0
        backtrack(step + 1, current_path + [0], current_cost + cost_to_0)
        
        # Caso 2: Ir para a linha 1 na estação 'step'
        cost_to_1 = a[1][step]
        if current_path[-1] != 1:
            cost_to_1 += t[0][step - 1]  # Transferência da linha 0 para a linha 1
        backtrack(step + 1, current_path + [1], current_cost + cost_to_1)
        
    # Inicializa o processo a partir da estação 0
    # Entrada na linha 0
    backtrack(1, [0], e[0] + a[0][0])
    # Entrada na linha 1
    backtrack(1, [1], e[1] + a[1][0])
    
    return best_cost, best_path
