# AgroClimate AI

## Nome Completo dos Integrantes do Grupo
- Ícaro Machado de Carvalho - RM 572804 
- Gabriel Henrique Borges Hombris - RM 566553 
- Carlos Eduardo Sanches Mariano - RM 561756 
- Nicolas Guinante – RM 570222 

## Descrição do Projeto
O AgroClimate AI é uma plataforma de terminal inteligente que cruza dados climáticos em tempo real para transformar informações complexas em análises automatizadas de risco para o setor agrícola. Ele gerencia o histórico de pesquisas, alertas e faz cálculos preventivos baseados no clima.

## Objetivo da Solução
Apoiar o produtor rural na tomada de decisões estratégicas, permitindo antecipar riscos climáticos como secas extremas ou geadas através de um Score de Risco automatizado.

## Tema Escolhido
Monitoramento climático e eventos extremos (Economia Espacial).

## Fonte dos Dados Utilizados
A API [OpenWeather](https://openweathermap.org/) (se a variável de ambiente `OPENWEATHER_API_KEY` não for providenciada, os dados caem num sistema de "Mock" interno dinâmico para garantir o funcionamento constante para a avaliação).

## Estruturas de Dados Implementadas
- **Fila (Queue):** Usada para criar uma fila de processamento em lote de buscas climáticas.
- **Lista Ligada (Linked List):** Armazena e exibe dinamicamente alertas de criticidade baseados no Score.
- **Pilha (Stack):** Armazena o histórico do menu (últimas opções acessadas).

## Algoritmos Utilizados
- **Merge Sort:** Algoritmo de ordenação aplicado de duas formas. Na opção 4 ordena do Maior para o Menor Score de Risco. Na opção 5 ordena alfabeticamente para permitir a busca binária.
- **Busca Binária:** Algoritmo de busca para encontrar rapidamente dados de uma cidade específica no histórico.

## Tecnologias e Bibliotecas Utilizadas
- Python 3
- `requests` (Requisições HTTP para API externa)
- `json` e `os` (Gerenciamento nativo de persistência de dados em disco)

## Explicação do Funcionamento
O sistema inicia apresentando um menu onde o usuário pode adicionar nomes de cidades numa **Fila**. Em seguida, ao "Processar a Fila", o sistema retira uma a uma enviando o nome para a API. Os dados de clima são extraídos, um Score de Risco é calculado e o resultado vai para um histórico. Se o risco for crítico, é armazenado em uma **Lista Ligada**. Posteriormente, o histórico pode ser **Ordenado** e **Buscado**. O histórico de dados é salvo fisicamente no arquivo `history.json` e recarregado nos acessos seguintes.

## Instruções de Execução

1. Recomenda-se o uso de um ambiente virtual (venv).
2. Instale as dependências executando no terminal:
   `pip install -r requirements.txt`
3. Execute a aplicação:
   `python main.py`

*(Opcional: Se desejar usar a API real da OpenWeather, declare a variável de ambiente antes de executar: `set OPENWEATHER_API_KEY=suachave` no Windows ou `export OPENWEATHER_API_KEY=suachave` no Linux/Mac)*


