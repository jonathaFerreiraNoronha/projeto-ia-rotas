# Rota Inteligente: Otimização de Entregas com Algoritmos de IA

## 1. Introdução e Contextualização do Cenário

Na era digital contemporânea, a agilidade e a eficiência operacional tornaram-se pilares fundamentais para a competitividade e o sucesso de empresas em praticamente todos os setores. No segmento de delivery de alimentos, um mercado caracterizado pela alta concorrência e pela crescente exigência dos consumidores por rapidez e qualidade, a otimização logística transcende o status de vantagem competitiva para se tornar uma condição essencial de sobrevivência.

É neste cenário dinâmico e desafiador que se insere a "Sabor Express", uma pequena empresa local de delivery de alimentos que, graças à qualidade de seus produtos, experimenta um rápido crescimento no volume de pedidos. No entanto, esse crescimento promissor expôs uma vulnerabilidade crítica em sua operação: a ausência de um sistema inteligente para o gerenciamento de suas rotas de entrega. Atualmente, os entregadores da empresa definem seus trajetos com base na ordem de chegada dos pedidos ou em sua própria intuição, uma metodologia que se mostra cada vez mais inadequada diante da demanda crescente.

A ineficiência deste processo manual resulta em uma série de consequências negativas que ameaçam a escalabilidade do negócio. Percursos longos e mal planejados levam a atrasos significativos nas entregas, o que gera insatisfação nos clientes e prejudica a fidelização. Além disso, rotas não otimizadas implicam um consumo maior de combustível, elevando os custos operacionais e reduzindo a margem de lucro da empresa.

Diante do exposto, o presente projeto tem como objetivo central desenvolver uma solução inteligente, fundamentada em algoritmos de Inteligência Artificial, para resolver precisamente este desafio. A proposta é criar um sistema capaz de analisar um conjunto de pontos de entrega, agrupá-los de forma lógica e eficiente e, por fim, determinar o menor caminho possível para atender a todos os pedidos, transformando a operação da "Sabor Express" em um processo proativo, eficiente e escalável.

## 2. Metodologia e Ferramentas Utilizadas

Para endereçar o complexo desafio logístico da "Sabor Express", foi adotada uma metodologia computacional estruturada em duas fases distintas, inspirada na estratégia de "dividir para conquistar". A abordagem visa decompor o problema geral de roteirização em subproblemas menores e mais fáceis de resolver.

A primeira fase consiste no **Agrupamento de Entregas por Proximidade (Clustering)**, onde foi utilizado o algoritmo **K-Means** para organizar os diversos pontos de entrega em zonas geográficas coesas. A segunda fase é a **Otimização da Rota Intra-Cluster (Roteirização)**, na qual, para cada zona definida, foi implementada a heurística do **"Vizinho Mais Próximo" (Nearest Neighbor)** para encontrar o menor caminho que conecta todos os pontos.

Para a implementação prática, as seguintes ferramentas foram empregadas:

* **Linguagem de Programação Python:** Escolhida como a base para o desenvolvimento da solução.
* **Biblioteca Pandas:** Utilizada para a manipulação e estruturação dos dados a partir do arquivo CSV.
* **Biblioteca Scikit-learn:** Forneceu a implementação do algoritmo K-Means para a fase de clustering.
* **Biblioteca Matplotlib:** Empregada para a visualização dos dados e dos resultados em gráficos.

## 3. Implementação da Solução

### 3.1. Agrupamento de Entregas com K-Means

Para organizar os pontos de entrega em zonas operacionais, foi empregado o algoritmo K-Means. Na implementação, a biblioteca `scikit-learn` foi utilizada, aplicando o modelo `KMeans` sobre as coordenadas extraídas do DataFrame. O hiperparâmetro `k` (número de clusters) foi definido para simular o número de entregadores disponíveis. O resultado foi a atribuição de um ID de cluster para cada ponto de entrega, segmentando todos os pedidos em zonas distintas.

### 3.2. Otimização de Rota com Vizinho Mais Próximo

Com as zonas já estabelecidas, a etapa seguinte foi determinar a sequência de visitação mais eficiente dentro de cada uma delas. Para isso, foi implementada a heurística do "Vizinho Mais Próximo". A implementação itera sobre cada cluster, e para cada um, constrói uma rota passo a passo. Partindo de um ponto inicial, o algoritmo utiliza uma função que calcula a distância euclidiana para encontrar, a cada passo, o ponto não visitado mais próximo, adicionando-o à rota até que todos os locais do cluster tenham sido incluídos.

## 4. Análise dos Resultados e Visualizações

A eficácia da solução é melhor compreendida através da comparação visual do cenário antes e depois da otimização.

### 4.1. Cenário Inicial: Entregas Não Otimizadas

A figura abaixo representa o problema em seu estado bruto, mostrando a dispersão dos pontos de entrega sem qualquer organização.

![Dispersão dos pontos de entrega antes da otimização.](outputs/grafico_inicial.png)

### 4.2. Cenário Pós-Otimização: Zonas e Rotas Inteligentes

Após a execução dos algoritmos, o cenário é radicalmente transformado, como ilustra a figura a seguir.

![Pontos de entrega agrupados em zonas com rotas otimizadas.](outputs/resultado_rotas.png)

A análise do segundo gráfico revela duas camadas de otimização: a **clusterização** (pontos em cores distintas) e a **roteirização** (a linha preta conectando os pontos de cada cluster). A solução atinge seu objetivo ao reduzir a distância percorrida e o tempo de entrega. Reconhece-se, contudo, a principal limitação do modelo: a heurística do "Vizinho Mais Próximo" nem sempre encontra a rota matematicamente ótima. Como melhorias futuras, sugere-se a implementação de algoritmos de roteirização mais avançados e a incorporação de dados do mundo real, como trânsito.

## 5. Conclusão

O projeto atingiu seu objetivo de desenvolver um protótipo funcional para otimizar as rotas de entrega da "Sabor Express" usando Inteligência Artificial. A metodologia de clusterização com K-Means e roteirização com "Vizinho Mais Próximo" provou ser eficaz, transformando um processo manual e caótico em uma operação lógica e eficiente. Este trabalho serve como uma prova de conceito robusta, demonstrando que é viável para pequenas empresas utilizarem IA para resolver desafios logísticos complexos, resultando em redução de custos, aumento de eficiência e maior satisfação do cliente.

## 6. Como Executar o Projeto

Siga os passos abaixo para executar a solução.

### Pré-requisitos
- Python 3.x
- pip

### Instalação

1.  Clone o repositório:
    ```bash
    git clone [https://docs.github.com/pt/repositories/creating-and-managing-repositories/quickstart-for-repositories](https://docs.github.com/pt/repositories/creating-and-managing-repositories/quickstart-for-repositories)
    ```
2.  Navegue até a pasta do projeto:
    ```bash
    cd projeto-ia-rotas
    ```
3.  Instale as dependências:
    ```bash
    pip install -r requirements.txt
    ```

### Execução

Para rodar o script e gerar os gráficos de otimização, execute o seguinte comando na raiz do projeto:

```bash
python src/roteirizador.py