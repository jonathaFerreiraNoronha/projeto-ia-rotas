# -*- coding: utf-8 -*-
"""
Script principal para o projeto Rota Inteligente.
...
"""

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
import numpy as np
import os

# --- ETAPA 1: CARREGAR OS DADOS ---

try:
    script_dir = os.path.dirname(__file__)
except NameError:
    script_dir = os.getcwd()

project_root = os.path.join(script_dir, '..')
caminho_arquivo = os.path.join(project_root, 'data', 'pontos_entrega.csv')

try:
    df_pontos = pd.read_csv(caminho_arquivo)
    print("Dados carregados com sucesso!")
except FileNotFoundError:
    print(f"Erro: O arquivo em '{os.path.abspath(caminho_arquivo)}' não foi encontrado.")
    print("Certifique-se de que o arquivo CSV está na pasta /data.")
    exit()

coordenadas = df_pontos[['coord_x', 'coord_y']]


# --- ETAPA 2: VISUALIZAR OS PONTOS INICIAIS ---

plt.figure(figsize=(10, 8))
plt.scatter(coordenadas['coord_x'], coordenadas['coord_y'], c='blue', marker='o')
plt.title('Visualização dos Pontos de Entrega (Sem Cluster)')
plt.xlabel('Coordenada X')
plt.ylabel('Coordenada Y')
plt.grid(True)
print("\nExibindo o gráfico com todos os pontos de entrega...")
plt.savefig(os.path.join(project_root, 'outputs', 'grafico_inicial.png'))
plt.show()


# --- ETAPA 3: APLICAR O ALGORITMO K-MEANS ---

k = 2
kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
df_pontos['cluster'] = kmeans.fit_predict(coordenadas)
print(f"\nAlgoritmo K-Means aplicado. {k} clusters foram criados.")


# --- ETAPA 4: CALCULAR E VISUALIZAR A ROTA PARA CADA CLUSTER ---

def calcular_distancia(p1, p2):
    return np.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)

fig, ax = plt.subplots(figsize=(12, 9))
cores = plt.cm.viridis(np.linspace(0, 1, k))
print("Calculando a rota otimizada para cada cluster...")

for i in range(k):
    # ===== A CORREÇÃO ESTÁ AQUI =====
    pontos_cluster = df_pontos[df_pontos['cluster'] == i][['coord_x', 'coord_y']].values
    
    if len(pontos_cluster) == 0:
        continue

    ax.scatter(pontos_cluster[:, 0], pontos_cluster[:, 1], color=cores[i], label=f'Zona {i+1}')

    ponto_de_partida = pontos_cluster[0]
    nao_visitados = list(pontos_cluster)
    rota = []
    ponto_atual = ponto_de_partida
    nao_visitados = [p for p in nao_visitados if not np.array_equal(p, ponto_atual)]
    rota.append(ponto_atual)

    while nao_visitados:
        vizinho_mais_proximo = min(nao_visitados, key=lambda ponto: calcular_distancia(ponto_atual, ponto))
        rota.append(vizinho_mais_proximo)
        nao_visitados = [p for p in nao_visitados if not np.array_equal(p, vizinho_mais_proximo)]
        ponto_atual = vizinho_mais_proximo

    rota_np = np.array(rota)
    ax.plot(rota_np[:, 0], rota_np[:, 1], color='black', linewidth=1.5, marker='o', markersize=5, linestyle='--')

ax.set_title(f'Rotas Otimizadas para as {k} Zonas de Entrega')
ax.set_xlabel('Coordenada X')
ax.set_ylabel('Coordenada Y')
ax.legend()
ax.grid(True)
print("Exibindo o gráfico final com as rotas otimizadas.")
plt.savefig(os.path.join(project_root, 'outputs', 'resultado_rotas.png'))
plt.show()