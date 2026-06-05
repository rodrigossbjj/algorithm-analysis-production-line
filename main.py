import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from utils.benchmark import run_benchmark_small, run_benchmark_large

def main():
    # Configuração de caminhos
    os.makedirs('data', exist_ok=True)
    os.makedirs('plots', exist_ok=True)
    
    small_csv = 'data/benchmark_small.csv'
    large_csv = 'data/benchmark_large.csv'
    
    # 1. Executar os Benchmarks
    run_benchmark_small(min_n=2, max_n=18, step=2, reps=10, output_csv=small_csv)
    run_benchmark_large(sizes=list(range(10, 2010, 20)), reps=10, output_csv=large_csv)
    
    # 2. Carregar e Processar Resultados
    print("\n--- Processando Resultados ---")
    df_small = pd.read_csv(small_csv)
    df_large = pd.read_csv(large_csv)
    
    # Agrupar por n e calcular a média
    mean_small = df_small.groupby('n').mean(numeric_only=True).reset_index()
    mean_large = df_large.groupby('n').mean(numeric_only=True).reset_index()
    
    # Estatísticas sobre a qualidade da solução (Tópico 1 - DP vs Guloso)
    # Diferença absoluta de custo: Custo(Guloso) - Custo(DP)
    df_large['cost_diff'] = df_large['cost_greedy'] - df_large['cost_dp']
    
    # Melhoria percentual: ((Custo(Guloso) - Custo(DP)) / Custo(Guloso)) * 100
    # Evita divisão por zero se o custo do Guloso for 0 (improvável no contexto, mas boa prática)
    df_large['improvement_pct'] = np.where(
        df_large['cost_greedy'] > 0,
        (df_large['cost_diff'] / df_large['cost_greedy']) * 100,
        0.0
    )
    
    # Razão de optimalidade (Custo Guloso / Custo DP)
    df_large['cost_ratio'] = np.where(
        df_large['cost_dp'] > 0,
        df_large['cost_greedy'] / df_large['cost_dp'],
        1.0
    )
    
    avg_diff = df_large['cost_diff'].mean()
    std_diff = df_large['cost_diff'].std()
    avg_pct = df_large['improvement_pct'].mean()
    std_pct = df_large['improvement_pct'].std()
    
    print(f"\nEstatísticas de Qualidade de Solução (Cenário Grande - DP vs Guloso):")
    print(f"  Economia média de custo da DP: {avg_diff:.2f} unidades de tempo (Desvio Padrão: {std_diff:.2f})")
    print(f"  Melhoria percentual média da DP: {avg_pct:.2f}% (Desvio Padrão: {std_pct:.2f}%)")
    
    # 3. Gerar Gráficos
    print("\n--- Gerando Gráficos ---")
    
    # Gráfico 1: Tempo de Execução para n Pequeno (Força Bruta, DP, Guloso) - Escala Logarítmica
    plt.figure(figsize=(10, 6))
    plt.plot(mean_small['n'], mean_small['t_bf'], marker='o', label='Força Bruta $O(2^n)$', color='#e74c3c', linewidth=2)
    plt.plot(mean_small['n'], mean_small['t_dp'], marker='s', label='Prog. Dinâmica $O(n)$', color='#2ecc71', linewidth=2)
    plt.plot(mean_small['n'], mean_small['t_greedy'], marker='^', label='Guloso $O(n)$', color='#3498db', linewidth=2)
    plt.yscale('log')
    plt.title('Tempo Médio de Execução - Entrada Pequena (Escala Semilog)', fontsize=14, pad=15)
    plt.xlabel('Tamanho da Entrada (n)', fontsize=12)
    plt.ylabel('Tempo de Execução (segundos, log)', fontsize=12)
    plt.grid(True, which="both", ls="--", alpha=0.5)
    plt.legend(fontsize=11)
    plt.tight_layout()
    plot_small_path = 'plots/time_comparison_small.png'
    plt.savefig(plot_small_path, dpi=150)
    plt.close()
    print(f"  Gráfico salvo: {plot_small_path}")
    
    # Gráfico 2: Tempo de Execução para n Grande (DP vs Guloso) - Escala Linear
    plt.figure(figsize=(10, 6))
    plt.plot(mean_large['n'], mean_large['t_dp'], label='Prog. Dinâmica $O(n)$', color='#2ecc71', linewidth=2)
    plt.plot(mean_large['n'], mean_large['t_greedy'], label='Guloso $O(n)$', color='#3498db', linewidth=2)
    plt.title('Tempo Médio de Execução - Entrada Grande (n até 2000)', fontsize=14, pad=15)
    plt.xlabel('Tamanho da Entrada (n)', fontsize=12)
    plt.ylabel('Tempo de Execução (segundos)', fontsize=12)
    plt.grid(True, ls="--", alpha=0.5)
    plt.legend(fontsize=11)
    plt.tight_layout()
    plot_large_path = 'plots/time_comparison_large.png'
    plt.savefig(plot_large_path, dpi=150)
    plt.close()
    print(f"  Gráfico salvo: {plot_large_path}")
    
    # Gráfico 3: Razão de Custo DP vs Guloso (Aproximação)
    plt.figure(figsize=(10, 6))
    plt.scatter(df_large['n'], df_large['cost_ratio'], alpha=0.4, color='#8e44ad', label='Instâncias de Teste', s=15)
    mean_ratio = df_large['cost_ratio'].mean()
    plt.axhline(y=mean_ratio, color='#d35400', linestyle='--', linewidth=2, 
                label=f'Razão Média: {mean_ratio:.4f} (+{avg_pct:.2f}% de ganho DP)')
    plt.title('Fator de Aproximação do Algoritmo Guloso (Custo Guloso / Custo DP)', fontsize=14, pad=15)
    plt.xlabel('Tamanho da Entrada (n)', fontsize=12)
    plt.ylabel('Razão (Custo Guloso / Custo DP)', fontsize=12)
    plt.grid(True, ls="--", alpha=0.5)
    plt.legend(fontsize=11)
    plt.tight_layout()
    plot_quality_path = 'plots/quality_comparison.png'
    plt.savefig(plot_quality_path, dpi=150)
    plt.close()
    print(f"  Gráfico salvo: {plot_quality_path}")
    
    print("\n--- Experimento Concluído com Sucesso! ---")

if __name__ == '__main__':
    main()
