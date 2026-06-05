import random

def generate_instance(n, time_min=5, time_max=50, transfer_min=2, transfer_max=15, seed=None):
    """
    Gera uma instância aleatória para o problema de Linha de Montagem.
    
    Parâmetros:
    n (int): Número de estações.
    time_min (int): Tempo mínimo de processamento em uma estação.
    time_max (int): Tempo máximo de processamento em uma estação.
    transfer_min (int): Tempo mínimo de transferência entre linhas.
    transfer_max (int): Tempo máximo de transferência entre linhas.
    seed (int): Semente para o gerador de números aleatórios (para reprodutibilidade).
    
    Retorna:
    dict: Dicionário contendo:
          - 'a': Tempos de processamento (matriz 2xn)
          - 't': Tempos de transferência (matriz 2x(n-1))
          - 'e': Tempos de entrada (lista com 2 elementos)
          - 'x': Tempos de saída (lista com 2 elementos)
    """
    if seed is not None:
        random.seed(seed)
        
    # Evita erros para n muito pequenos
    if n < 1:
        raise ValueError("O número de estações (n) deve ser pelo menos 1.")
        
    a = [
        [random.randint(time_min, time_max) for _ in range(n)],
        [random.randint(time_min, time_max) for _ in range(n)]
    ]
    
    # Se n == 1, não há transferência necessária
    if n == 1:
        t = [[], []]
    else:
        t = [
            [random.randint(transfer_min, transfer_max) for _ in range(n - 1)],
            [random.randint(transfer_min, transfer_max) for _ in range(n - 1)]
        ]
        
    e = [random.randint(1, 10), random.randint(1, 10)]
    x = [random.randint(1, 10), random.randint(1, 10)]
    
    return {
        'a': a,
        't': t,
        'e': e,
        'x': x
    }
