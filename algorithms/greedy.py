def solve_greedy(a, t, e, x):
    """
    Algoritmo guloso ingênuo para o problema de Linha de Montagem.
    A cada etapa, decide localmente se permanece na mesma linha ou se muda de linha
    com base no menor custo imediato (processamento + transferência, se houver).
    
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
        
    path = [0] * n
    
    # Decisão inicial: entrar na linha 1 (0) ou linha 2 (1)
    if e[0] + a[0][0] <= e[1] + a[1][0]:
        path[0] = 0
        total_time = e[0] + a[0][0]
    else:
        path[0] = 1
        total_time = e[1] + a[1][0]
        
    for j in range(1, n):
        curr_line = path[j-1]
        other_line = 1 - curr_line
        
        # Custo imediato para continuar na mesma linha
        cost_stay = a[curr_line][j]
        # Custo imediato para trocar de linha (inclui tempo de transferência)
        cost_switch = t[curr_line][j-1] + a[other_line][j]
        
        if cost_stay <= cost_switch:
            path[j] = curr_line
            total_time += cost_stay
        else:
            path[j] = other_line
            total_time += cost_switch
            
    # Adiciona o custo de saída
    total_time += x[path[-1]]
    
    return total_time, path
