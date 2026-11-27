# 📦 Sistema de Controle de Estoque Cliente/Servidor

Projeto desenvolvido para a disciplina de **Estrutura de Dados 2**, com foco na implementação de uma arquitetura Cliente/Servidor utilizando comunicação TCP através de sockets.

O sistema permite que um cliente realize o cadastro e gerenciamento de produtos em estoque, enviando as informações para um servidor responsável pelo processamento dos dados. O servidor executa a ordenação dos produtos utilizando o algoritmo **Bubble Sort**, gera estatísticas do estoque e devolve os resultados para o cliente.

---

## 🎯 Objetivo

Desenvolver um sistema distribuído capaz de:

- Cadastrar produtos e controlar suas quantidades em estoque.
- Realizar comunicação entre cliente e servidor utilizando TCP.
- Processar dados remotamente utilizando sockets.
- Ordenar produtos com base na quantidade em estoque.
- Gerar estatísticas sobre o estoque.
- Demonstrar conceitos de Estrutura de Dados, Redes de Computadores e Programação Cliente/Servidor.

---

## 🛠 Tecnologias Utilizadas

- Python 3.x
- Socket TCP
- JSON
- Threading
- Bubble Sort
- Estrutura de Dados
- Programação Cliente/Servidor
- Git
- GitHub

---

## 📂 Estrutura do Projeto

```text
Projeto_Integrador/
│
├── cliente.py
├── servidor.py
├── README.md
│
└── Documentação
```

---

## ⚙️ Funcionamento do Sistema

### Cliente

O cliente fornece uma interface em modo terminal para:

- Cadastrar produtos.
- Buscar produtos pelo nome.
- Listar produtos cadastrados.
- Processar o estoque.
- Limpar o estoque.
- Escolher o tipo de ordenação.
- Receber estatísticas geradas pelo servidor.

### Servidor

O servidor permanece aguardando conexões TCP e é responsável por:

- Receber os produtos enviados pelo cliente.
- Processar os dados recebidos.
- Ordenar produtos utilizando Bubble Sort.
- Gerar estatísticas do estoque.
- Retornar os resultados ao cliente.
- Atender múltiplos clientes simultaneamente através de Threads.
- Manter o serviço ativo mesmo diante de erros individuais de conexão.

---

## 🔄 Fluxo de Comunicação

```text
+-------------+
|   CLIENTE   |
+-------------+
       |
       | Cadastro de Produtos
       |
       ▼
+-------------+
| Serialização|
|    JSON     |
+-------------+
       |
       | TCP Socket
       ▼
+-------------+
|  SERVIDOR   |
+-------------+
       |
       | Bubble Sort
       | Estatísticas
       ▼
+-------------+
| Processamento|
+-------------+
       |
       | Retorno JSON
       ▼
+-------------+
|   CLIENTE   |
+-------------+
```

---

## 🚀 Como Executar

### 1. Clonar o Repositório

```bash
git clone https://github.com/gabrielpantalhao/Projeto_Integrador.git
```

### 2. Entrar na Pasta do Projeto

```bash
cd Projeto_Integrador
```

### 3. Executar o Servidor

Abra um terminal e execute:

```bash
python servidor.py
```

ou

```bash
py servidor.py
```

Saída esperada:

```text
============================================================
SERVIDOR DE CONTROLE DE ESTOQUE
============================================================
IP........: 127.0.0.1
PORTA.....: 5000
STATUS....: ONLINE
============================================================
Aguardando conexões...
```

### 4. Executar o Cliente

Abra um segundo terminal e execute:

```bash
python cliente.py
```

ou

```bash
py cliente.py
```

---

## 📝 Exemplo de Utilização

### Cadastro dos Produtos

```text
Nome do produto: Arroz
Quantidade: 50

Nome do produto: Feijão
Quantidade: 10

Nome do produto: Açúcar
Quantidade: 80
```

### Escolha da Ordenação

```text
[1] Crescente
[2] Decrescente

Escolha: 1
```

### Resultado Recebido do Servidor

```text
============================================================
ESTOQUE ORDENADO
============================================================

101 | Feijão | 10 ⚠ ESTOQUE BAIXO
102 | Arroz | 50
103 | Açúcar | 80

============================================================
ESTATÍSTICAS
============================================================

Produtos cadastrados: 3

Quantidade total em estoque: 140

Maior estoque:
Açúcar (80)

Menor estoque:
Feijão (10)
```

---

## 📊 Algoritmos e Estruturas de Dados

### Bubble Sort

O algoritmo utilizado para ordenação é o Bubble Sort.

Funcionamento:

1. Compara elementos vizinhos.
2. Troca posições quando necessário.
3. Repete o processo até ordenar toda a lista.

Exemplo:

```text
80 50 10

↓

50 10 80

↓

10 50 80
```

Complexidade:

```text
O(n²)
```

---

### Estrutura de Armazenamento

Os produtos são armazenados em uma lista de dicionários:

```python
[
    {
        "codigo": 101,
        "nome": "Arroz",
        "quantidade": 50
    },
    {
        "codigo": 102,
        "nome": "Feijão",
        "quantidade": 10
    }
]
```

---

## 🌐 Comunicação de Rede

O projeto utiliza comunicação TCP através de sockets.

Configuração padrão:

```python
HOST = "127.0.0.1"
PORT = 5000
```

### Parâmetros

| Parâmetro | Valor |
|-----------|---------|
| Protocolo | TCP |
| Endereço IP | 127.0.0.1 |
| Porta | 5000 |
| Formato dos Dados | JSON |

---

## ✅ Funcionalidades Implementadas

- Cadastro de produtos.
- Geração automática de código dos produtos.
- Controle de quantidade em estoque.
- Busca de produtos por nome.
- Listagem de produtos cadastrados.
- Alerta automático para estoque baixo.
- Limpeza completa do estoque.
- Comunicação Cliente/Servidor utilizando TCP.
- Serialização de dados em JSON.
- Ordenação crescente.
- Ordenação decrescente.
- Ordenação utilizando Bubble Sort.
- Geração de estatísticas do estoque.
- Tratamento de dados inválidos.
- Tratamento de falhas de conexão.
- Tratamento de respostas incorretas.
- Suporte a múltiplos clientes utilizando Threads.
- Encerramento seguro das conexões.

---

## 🛡️ Tratamento de Erros

O sistema implementa validações para garantir a integridade das informações:

### Cliente

- Nome de produto vazio.
- Quantidade inválida.
- Quantidade negativa.
- Produto duplicado.
- Opções inválidas do menu.
- Servidor indisponível.
- Resposta inválida do servidor.

### Servidor

- JSON inválido.
- Campos ausentes.
- Cliente desconectado inesperadamente.
- Exceções durante o processamento.
- Falhas individuais sem interromper o serviço principal.

---

## 📈 Estatísticas Geradas

Após o processamento, o servidor retorna:

- Quantidade total de produtos cadastrados.
- Soma total dos itens em estoque.
- Produto com maior quantidade.
- Produto com menor quantidade.

---

## 🔮 Melhorias Futuras

- Interface gráfica utilizando Tkinter.
- Persistência de dados em arquivo JSON.
- Integração com banco de dados SQLite.
- Cadastro de categorias.
- Controle de usuários.
- Sistema de login e autenticação.
- Relatórios em PDF.
- Dashboard gráfico com indicadores.
- Histórico de movimentações.
- Controle de entrada e saída de estoque.
- API REST para integração com outros sistemas.
- Comunicação entre computadores em redes diferentes.

---

## 👨‍💻 Integrantes

- Gabriel Pantalhão
- Eduardo Nicolau
- Caio Fernandes

---

## 📚 Disciplina

**Estrutura de Dados 2**

### Projeto Integrador

Sistema Cliente/Servidor para transmissão, processamento e ordenação de dados utilizando sockets TCP, estruturas de dados e algoritmos de ordenação.

---

## 🏆 Resultados do Projeto

O sistema demonstra, na prática, conceitos fundamentais de:

- Estrutura de Dados
- Algoritmos de Ordenação
- Redes de Computadores
- Programação Concorrente
- Comunicação Cliente/Servidor
- Manipulação de Dados em JSON
- Tratamento de Erros
- Desenvolvimento de Aplicações Distribuídas

Constituindo uma aplicação funcional capaz de simular operações básicas de um sistema de controle de estoque utilizando processamento distribuído.