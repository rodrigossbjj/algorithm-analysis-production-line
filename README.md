# Experimento 7.3: Alocação de Linha de Montagem (Assembly Line Scheduling)

Este repositório contém o código-fonte, os scripts de benchmarking e a análise experimental desenvolvidos para o **Experimento 7.3: Linha de Montagem**, seguindo as diretrizes e regras especificadas pelo professor (Tópicos 1 a 5).

---

## 📋 Contexto do Problema

Em uma fábrica com duas linhas de montagem (Linha 1 e Linha 2), cada produto deve passar por uma sequência de $n$ estações para ser montado. Para cada estação $j$:
- Existe um tempo de processamento associado na Linha 1 ($a_{1,j}$) e na Linha 2 ($a_{2,j}$).
- O produto pode permanecer na mesma linha ou trocar de linha ao passar da estação $j$ para a estação $j+1$, pagando um custo de transferência ($t_{1,j}$ para transferir da Linha 1 para a 2, ou $t_{2,j}$ para transferir da Linha 2 para a 1).
- Existem custos iniciais para entrar nas linhas ($e_1, e_2$) e custos finais para sair das linhas ($x_1, x_2$).

O objetivo é **determinar o menor tempo total** necessário para completar a montagem e **reconstruir o caminho ótimo** tomado pelo produto.

---

## 🛠️ Estrutura do Projeto

A organização de pastas foi projetada de forma modular para facilitar a leitura do código, a execução dos benchmarks e a importação direta para plataformas como o Google Colab:

```text
algorithm-analysis-production-line/
│
├── algorithms/                 # Implementação isolada dos algoritmos
│   ├── __init__.py             # Exposição das funções
│   ├── brute_force.py          # Força Bruta O(2^n)
│   ├── greedy.py               # Algoritmo Guloso O(n) (heurística imediata)
│   └── dp.py                   # Programação Dinâmica O(n) (ótimo global)
│
├── utils/                      # Funções de suporte
│   ├── __init__.py             # Exposição das funções utilitárias
│   ├── generator.py            # Gerador automático de instâncias com semente (seed)
│   └── benchmark.py            # Framework de testes e medições de tempos/custos
│
├── data/                       # Resultados brutos salvos em CSV
│   ├── benchmark_small.csv     # Resultados n = 2 a 18 (inclui Força Bruta)
│   └── benchmark_large.csv     # Resultados n = 10 a 2000 (DP vs Guloso)
│
├── plots/                      # Gráficos comparativos gerados
│   ├── time_comparison_small.png  # Gráfico semilog (Força Bruta, DP, Guloso)
│   ├── time_comparison_large.png  # Gráfico linear (DP vs Guloso)
│   └── quality_comparison.png     # Fator de aproximação (DP vs Guloso)
│
├── venv/                       # Ambiente virtual Python local (opcional)
├── main.py                     # Script principal de execução dos testes e geração de plots
├── notebook.ipynb              # Jupyter Notebook ideal para importação no Google Colab
├── experimento.pdf             # Documento de especificações original do professor
└── README.md                   # Relatório técnico completo do experimento (este arquivo)
```

---

## 🚀 Como Executar o Experimento

### 1. Pré-requisitos
Certifique-se de ter o Python 3 instalado no sistema. Recomenda-se criar um ambiente virtual para instalar as dependências de análise de dados.

### 2. Configurando o Ambiente e Instalando Dependências
```bash
# Cria o ambiente virtual
python3 -m venv venv

# Ativa o ambiente virtual
source venv/bin/activate  # No Linux/macOS
# venv\Scripts\activate   # No Windows

# Atualiza o pip e instala as dependências
pip install --upgrade pip
pip install pandas matplotlib numpy
```

### 3. Rodando o Experimento Completo
Para executar as simulações, validar a corretude das saídas e gerar os arquivos de dados e gráficos:
```bash
python main.py
```
Esse comando executará automaticamente:
- O benchmark pequeno ($n = 2$ até $18$, em passos de $2$), comparando a Força Bruta com os outros dois algoritmos (10 instâncias por tamanho).
- O benchmark grande ($n = 10$ até $2000$, em passos de $20$), comparando a Programação Dinâmica e o Algoritmo Guloso (10 instâncias por tamanho, totalizando 1000 rodadas).
- A validação de que os algoritmos de Força Bruta e Programação Dinâmica retornam o mesmo valor de custo ótimo.
- A geração e salvamento de três plots em alta resolução na pasta `plots/`.

---

## 📈 Análise de Resultados e Discussão

Os resultados salvos nas execuções comprovam experimentalmente o comportamento assintótico dos algoritmos.

### 1. Tempo de Execução (Cenário Pequeno: Força Bruta vs. DP vs. Guloso)
O gráfico em escala semilogarítmica (`plots/time_comparison_small.png`) demonstra claramente o crescimento exponencial do algoritmo de Força Bruta. Enquanto o tempo da Força Bruta cresce em formato de reta (exponencial no semilog), os tempos do Guloso e da Programação Dinâmica se mantêm na ordem de microssegundos e estáveis.

*Abaixo está o gráfico gerado:*
![Time Comparison Small](plots/time_comparison_small.png)

### 2. Tempo de Execução (Cenário Grande: DP vs. Guloso)
No gráfico de escala linear (`plots/time_comparison_large.png`), que compara os algoritmos DP e Guloso para vetores de tamanho de até $n = 2000$, ambos exibem comportamento linear $O(n)$, o que corrobora a análise teórica. O tempo total de execução para $n=2000$ é extremamente baixo (na ordem de milissegundos).

*Abaixo está o gráfico gerado:*
![Time Comparison Large](plots/time_comparison_large.png)

### 3. Comparação de Qualidade de Custo (DP vs. Guloso)
A Programação Dinâmica sempre alcança a solução ótima global. Por outro lado, o Algoritmo Guloso, ao escolher localmente a estação mais barata e ignorar o custo de transferência futuro, produz custos sub-ótimos.

Medimos a qualidade por meio da razão de custo:
$$\text{Razão} = \frac{\text{Custo}(Guloso)}{\text{Custo}(DP)}$$

Abaixo estão os resultados consolidados para 1000 execuções do cenário grande:
- **Melhoria percentual média obtida pela DP**: **2.42%**
- **Desvio Padrão da melhoria**: **0.52%**
- **Ganho percentual máximo em uma instância**: **4.87%**
- Em **100%** das instâncias, a DP gerou um custo menor ou igual ao algoritmo guloso.

O gráfico de dispersão abaixo ilustra o Fator de Aproximação (Razão) nas instâncias de teste:
![Quality Comparison](plots/quality_comparison.png)

---

## 🧠 Análise Teórica e Complexidade

| Algoritmo | Complexidade de Tempo | Complexidade de Espaço | Garante Ótimo Global? |
| :--- | :---: | :---: | :---: |
| **Força Bruta** | $O(2^n)$ | $O(n)$ (pilha recursiva) | **Sim** |
| **Algoritmo Guloso** | $O(n)$ | $O(n)$ (caminho final) | **Não** (solução sub-ótima) |
| **Programação Dinâmica** | $O(n)$ | $O(n)$ (tabelas e caminho) | **Sim** |

### Discussão Matemática:
O Algoritmo Guloso faz a escolha $\min(a_{i,j}, t_{i,j-1} + a_{3-i,j})$ no instante $j$. Embora pareça razoável, isso pode ser catastrófico se a estação $j+1$ da outra linha for extremamente rápida, compensando com sobras o tempo de transferência inicial. 

A Programação Dinâmica resolve isso construindo de forma bottom-up a solução ótima de tamanho $j$ baseando-se nas soluções ótimas de tamanho $j-1$. Como a decisão de cada estação depende apenas da decisão ótima da estação imediatamente anterior, a propriedade de subestrutura ótima é preservada, garantindo a otimalidade global em tempo linear $O(n)$.

---

## 📹 Roteiro Sugerido para o Vídeo no YouTube (Tópicos 4 e 5)

A entrega exige um vídeo explicando o experimento. Abaixo, sugerimos um roteiro de slides e postura para gravação:

1. **Introdução (1 min)**:
   - Apresente-se, informe seu nome e o tema: *Experimento 7.3 - Problema da Linha de Montagem*.
   - Explique brevemente o problema (duas linhas de montagem concorrentes, custos de processamento, transferência e entrada/saída).
2. **Algoritmos Comparados (2 min)**:
   - **Força Bruta**: Explique que testa todos os caminhos possíveis, resultando em complexidade $O(2^n)$.
   - **Guloso**: Explique que decide de forma míope no passo atual (complexidade $O(n)$).
   - **Programação Dinâmica**: Explique como funciona o cálculo acumulado bottom-up (equações do Cormen) e a reconstrução do caminho no vetor de decisões (complexidade $O(n)$).
3. **Metodologia (2 min)**:
   - Destaque que foram realizadas 10 execuções para cada tamanho de entrada com o mesmo conjunto de dados aleatórios (teste justo).
   - Mostre como a Força Bruta foi limitada a $n=18$ devido ao crescimento exponencial, enquanto a DP e o Guloso rodaram até $n=2000$ (100 tamanhos diferentes).
4. **Resultados de Tempo (2 min)**:
   - Abra os gráficos `time_comparison_small.png` e `time_comparison_large.png` e explique a diferença visual das curvas.
   - Enfatize a curva exponencial no gráfico semilog e o comportamento linear no gráfico grande.
5. **Resultados de Qualidade (2 min)**:
   - Mostre a média e o desvio padrão obtidos (Melhoria média da DP de 2.42%, Desvio Padrão de 0.52%).
   - Explique graficamente (`plots/quality_comparison.png`) por que a DP é superior em relação à abordagem gulosa míope.
6. **Conclusão (1 min)**:
   - Recapitule a importância da Programação Dinâmica para transformar um problema exponencial ($O(2^n)$) em linear ($O(n)$) com garantia de optimalidade.

> [!TIP]
> **Dicas de Gravação:**
> - Mantenha a duração do vídeo entre **5 e 10 minutos** (vídeos longos demais ou curtos demais perdem engajamento).
> - Grave a tela compartilhando este repositório ou rodando o `notebook.ipynb` em tempo real.
> - Evite ler o texto diretamente; fale com naturalidade focando nas curvas dos gráficos.
