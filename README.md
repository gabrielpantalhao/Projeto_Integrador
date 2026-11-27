# 📦 Sistema de Controle de Estoque Cliente/Servidor

Projeto desenvolvido para a disciplina de Estrutura de Dados 2.

O sistema utiliza a arquitetura Cliente/Servidor através de sockets TCP, permitindo que um cliente envie uma lista de produtos e suas quantidades para um servidor. O servidor recebe os dados, realiza a ordenação utilizando o algoritmo Bubble Sort e retorna a lista organizada ao cliente.

---

## 🎯 Objetivo

Implementar um sistema distribuído capaz de:

- Cadastrar produtos e quantidades em estoque.
- Enviar os dados ao servidor utilizando TCP.
- Processar os dados remotamente.
- Ordenar os produtos pela quantidade em estoque.
- Retornar os dados ordenados ao cliente.

---

## 🛠 Tecnologias Utilizadas

- Python 3.x
- Socket TCP
- JSON
- Estrutura de Dados
- Bubble Sort
- Git / GitHub

---

## 📂 Estrutura do Projeto

```text
Projeto_Integrador/
│
├── cliente.py
├── servidor.py
└── README.md
```

---

## ⚙️ Funcionamento do Sistema

### Cliente

Responsável por:

- Cadastrar produtos.
- Armazenar temporariamente os produtos.
- Enviar os dados ao servidor.
- Receber a lista ordenada.
- Exibir o resultado ao usuário.

### Servidor

Responsável por:

- Aguardar conexões TCP.
- Receber os produtos enviados.
- Ordenar os produtos utilizando Bubble Sort.
- Retornar a lista ordenada.
- Encerrar a conexão.

---

## 🔄 Fluxo de Comunicação

```text
+------------+
|  CLIENTE   |
+------------+
       |
       | Envia produtos
       ▼
+------------+
| SERVIDOR   |
+------------+
       |
       | Ordena os dados
       ▼
+------------+
| BubbleSort |
+------------+
       |
       | Retorna resultado
       ▼
+------------+
|  CLIENTE   |
+------------+
```

---

## 🚀 Como Executar

### 1. Clonar o repositório

```bash
git clone https://github.com/gabrielpantalhao/Projeto_Integrador.git
```

### 2. Entrar na pasta

```bash
cd Projeto_Integrador
```

### 3. Executar o servidor

Abra um terminal:

```bash
python servidor.py
```

ou

```bash
py servidor.py
```

Saída esperada:

```text
==================================================
SERVIDOR DE CONTROLE DE ESTOQUE
Servidor iniciado em 127.0.0.1:5000
Aguardando conexões...
==================================================
```

### 4. Executar o cliente

Abra um segundo terminal:

```bash
python cliente.py
```

ou

```bash
py cliente.py
```

---

## 📝 Exemplo de Utilização

### Cadastro

```text
Nome do produto: Arroz
Quantidade em estoque: 50

Nome do produto: Feijão
Quantidade em estoque: 20

Nome do produto: Açúcar
Quantidade em estoque: 80
```

### Resultado retornado pelo servidor

```text
ESTOQUE ORDENADO

1° Feijão - 20
2° Arroz - 50
3° Açúcar - 80
```

---

## 📊 Algoritmo Utilizado

O algoritmo escolhido para ordenação foi o Bubble Sort.

Funcionamento:

1. Compara elementos vizinhos.
2. Troca suas posições caso estejam fora da ordem.
3. Repete o processo até que toda a lista esteja ordenada.

Exemplo:

```text
50 20 80

↓

20 50 80
```

Complexidade:

```text
O(n²)
```

---

## 🌐 Comunicação de Rede

O projeto utiliza:

- Protocolo TCP
- Endereço IP: 127.0.0.1
- Porta: 5000

Configuração utilizada:

```python
HOST = "127.0.0.1"
PORT = 5000
```

---

## ✅ Funcionalidades Implementadas

- Cadastro de produtos.
- Cadastro de quantidade em estoque.
- Comunicação Cliente/Servidor.
- Serialização em JSON.
- Ordenação por Bubble Sort.
- Retorno dos resultados ao cliente.
- Tratamento básico de conexão.

---

## 🔮 Melhorias Futuras

- Interface gráfica com Tkinter.
- Persistência em banco de dados SQLite.
- Cadastro de código do produto.
- Estoque mínimo.
- Exclusão de produtos.
- Atualização de estoque.
- Múltiplos clientes simultâneos com Threads.

---

## 👨‍💻 Integrantes

- Gabriel Pantalhão
- Eduardo Nicolau
- Caio Fernandes

---

## 📚 Disciplina

Estrutura de Dados 2

Projeto Integrador: Sistema Cliente/Servidor com transmissão e ordenação de dados utilizando sockets TCP.