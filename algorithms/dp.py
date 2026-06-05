def solve_dp(a, t, e, x):
    """
    Algoritmo de programação dinâmica para o problema de Linha de Montagem.
    Retorna o menor tempo possível e o caminho correspondente de estações.
    Complexidade: O(n) tanto para tempo quanto para espaço.
    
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
        
    # f[0][j] armazena o tempo mínimo para a estação j na linha 0
    # f[1][j] armazena o tempo mínimo para a estação j na linha 1
    f = [[0] * n for _ in range(2)]
    
    # l[0][j] armazena a linha de origem para chegar na estação j na linha 0
    # l[1][j] armazena a linha de origem para chegar na estação j na linha 1
    l = [[0] * n for _ in range(2)]
    
    # Casos base (estação 0)
    f[0][0] = e[0] + a[0][0]
    f[1][0] = e[1] + a[1][0]
    
    for j in range(1, n):
        # Opções para alcançar a linha 0 na estação j:
        cost_stay_0 = f[0][j - 1] + a[0][j]
        cost_switch_0 = f[1][j - 1] + t[1][j - 1] + a[0][j]
        
        if cost_stay_0 <= cost_switch_0:
            f[0][j] = cost_stay_0
            l[0][j] = 0
        else:
            f[0][j] = cost_switch_0
            l[0][j] = 1
            
        # Opções para alcançar a linha 1 na estação j:
        cost_stay_1 = f[1][j - 1] + a[1][j]
        cost_switch_1 = f[0][j - 1] + t[0][j - 1] + a[1][j]
        
        if cost_stay_1 <= cost_switch_1:
            f[1][j] = cost_stay_1
            l[1][j] = 1
        else:
            f[1][j] = cost_switch_1
            l[1][j] = 0
            
    # Custo final considerando tempos de saída
    cost_exit_0 = f[0][n - 1] + x[0]
    cost_exit_1 = f[1][n - 1] + x[1]
    
    if cost_exit_0 <= cost_exit_1:
        best_cost = cost_exit_0
        last_line = 0
    else:
        best_cost = cost_exit_1
        last_line = 1
        
    # Reconstrução do caminho ótimo de trás para frente
    path = [0] * n
    path[n - 1] = last_line
    for j in range(n - 1, 0, -1):
        path[j - 1] = l[path[j]][j]
        
    return best_cost, path
