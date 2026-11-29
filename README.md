# 🔢 Sistema de Ordenação de Números Cliente/Servidor

Projeto desenvolvido para a disciplina de **Estrutura de Dados 2**, com foco na implementação de uma arquitetura Cliente/Servidor utilizando comunicação TCP através de sockets.

O sistema permite que um cliente envie uma sequência de números inteiros para um servidor, responsável por processar os dados e realizar a ordenação utilizando o algoritmo **Merge Sort**. Após o processamento, o servidor retorna a sequência ordenada ao cliente.

A aplicação utiliza Python, sockets TCP e Threads para demonstrar conceitos de comunicação em rede, processamento de dados e algoritmos de ordenação.

---

## 🎯 Objetivo

Desenvolver um sistema distribuído capaz de:

- Receber uma sequência de números inteiros através de uma interface em modo terminal.
- Estabelecer comunicação entre cliente e servidor utilizando TCP.
- Transmitir dados entre processos através de sockets.
- Processar remotamente uma sequência de números.
- Ordenar os números utilizando o algoritmo Merge Sort.
- Retornar os resultados processados ao cliente.
- Permitir o atendimento de múltiplos clientes simultaneamente.
- Demonstrar conceitos de Estrutura de Dados, Redes de Computadores e Programação Cliente/Servidor.

---

## 🛠 Tecnologias Utilizadas

- Python 3.x
- Socket TCP
- Threading
- Merge Sort
- Listas
- Recursividade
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
└── Documentação/
```

---

## ⚙️ Funcionamento do Sistema

### Cliente

O cliente fornece uma interface em modo terminal para:

- Estabelecer conexão com o servidor.
- Informar uma sequência de números inteiros separados por espaço.
- Validar a entrada fornecida pelo usuário.
- Enviar os números ao servidor através de um socket TCP.
- Receber a sequência ordenada.
- Exibir o resultado do processamento.
- Tratar possíveis erros de conexão e comunicação.

### Servidor

O servidor permanece aguardando conexões TCP e é responsável por:

- Receber os números enviados pelo cliente.
- Interpretar os dados recebidos.
- Validar e converter os números para inteiros.
- Processar a sequência utilizando o algoritmo Merge Sort.
- Retornar os números ordenados ao cliente.
- Atender múltiplos clientes simultaneamente através de Threads.
- Encerrar as conexões após o processamento.

---

## 🔄 Fluxo de Comunicação

```text
+------------------+
|     CLIENTE      |
+------------------+
         |
         | Entrada de números inteiros
         |
         ▼
+------------------+
| Validação dos    |
| dados de entrada |
+------------------+
         |
         | Envio dos números
         ▼
+------------------+
|   SOCKET TCP     |
+------------------+
         |
         ▼
+------------------+
|     SERVIDOR     |
+------------------+
         |
         | Recebimento dos dados
         ▼
+------------------+
|    MERGE SORT    |
+------------------+
         |
         | Sequência ordenada
         ▼
+------------------+
|  SOCKET TCP      |
+------------------+
         |
         | Retorno dos números
         ▼
+------------------+
|     CLIENTE      |
+------------------+
         |
         ▼
  Exibição do resultado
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

Ou, no Windows:

```bash
py servidor.py
```

Saída esperada:

```text
Servidor TCP aguardando conexões na porta 5000...
```

### 4. Executar o Cliente

Abra um segundo terminal e execute:

```bash
python cliente.py
```

Ou:

```bash
py cliente.py
```

O cliente solicitará uma sequência de números inteiros separados por espaço.

**Importante:** O servidor deve estar em execução antes de iniciar o cliente.

---

## 📝 Exemplo de Utilização

### Entrada do Cliente

```text
Digite os números separados por espaço: 50 10 80 30 5
```

### Processamento do Servidor

```text
Conectado a um cliente (127.0.0.1:xxxxx).
Recebendo os números: 50 10 80 30 5
Ordenando os números...
Enviando números ordenados: 5 10 30 50 80
```

### Resultado Recebido pelo Cliente

```text
Números ordenados recebidos do servidor: 5 10 30 50 80
```

---

## 📊 Algoritmo de Ordenação

### Merge Sort

O algoritmo utilizado para ordenar os números é o Merge Sort, um algoritmo de ordenação baseado na estratégia de divisão e conquista.

Seu funcionamento consiste em dividir a sequência em partes menores, ordenar essas partes recursivamente e, posteriormente, intercalar os elementos para formar uma sequência ordenada.

### Funcionamento

1. Verifica se a lista possui zero ou um elemento. Nesse caso, ela já está ordenada.
2. Divide a lista em duas partes.
3. Ordena recursivamente cada uma das partes.
4. Intercala as duas partes ordenadas.
5. Retorna a sequência completamente ordenada.

### Exemplo

```text
Sequência inicial:

50 10 80 30

        |
        ▼

Divisão:

50 10    |    80 30

        |
        ▼

Ordenação das partes:

10 50    |    30 80

        |
        ▼

Intercalação:

10 30 50 80
```

### Complexidade

| Operação | Complexidade |
|---|---|
| Melhor caso | O(n log n) |
| Caso médio | O(n log n) |
| Pior caso | O(n log n) |
| Espaço auxiliar | O(n) |

O Merge Sort apresenta complexidade de tempo O(n log n), sendo eficiente para ordenar grandes sequências de dados.

---

## 🧱 Estruturas de Dados Utilizadas

### Listas

Os números recebidos pelo servidor são armazenados em uma lista de inteiros.

Exemplo:

```python
numeros = [50, 10, 80, 30, 5]
```

Durante a execução do Merge Sort, a lista é dividida em sublistas menores, que são ordenadas e posteriormente intercaladas.

### Recursividade

O algoritmo utiliza chamadas recursivas para dividir a sequência até que cada parte possua apenas um elemento.

A recursividade permite implementar a estratégia de divisão e conquista de maneira organizada.

---

## 🌐 Comunicação de Rede

O projeto utiliza comunicação TCP através de sockets.

O protocolo TCP permite a transmissão confiável dos dados entre cliente e servidor, garantindo a entrega ordenada dos bytes transmitidos.

### Configuração

```python
# Cliente
HOST = "127.0.0.1"
PORT = 5000

# Servidor
HOST = "0.0.0.0"
PORT = 5000
```

### Parâmetros

| Parâmetro | Valor |
|---|---|
| Protocolo | TCP |
| Endereço do cliente | 127.0.0.1 |
| Endereço de escuta do servidor | 0.0.0.0 |
| Porta | 5000 |
| Formato dos dados | Texto UTF-8 |

### Funcionamento da transmissão

1. O cliente estabelece uma conexão TCP com o servidor.
2. O usuário informa os números que deseja ordenar.
3. O cliente envia a sequência de números como texto.
4. O servidor recebe e interpreta os dados.
5. O servidor executa o Merge Sort.
6. O servidor envia a sequência ordenada.
7. O cliente recebe e exibe o resultado.
8. A conexão é encerrada.

---

## ✅ Funcionalidades Implementadas

- Entrada de números inteiros pelo cliente.
- Validação da entrada fornecida pelo usuário.
- Comunicação Cliente/Servidor utilizando TCP.
- Transmissão de dados através de sockets.
- Ordenação crescente de números inteiros.
- Implementação do algoritmo Merge Sort.
- Divisão recursiva de listas.
- Intercalação de listas ordenadas.
- Retorno dos resultados processados ao cliente.
- Atendimento de múltiplos clientes simultaneamente utilizando Threads.
- Tratamento de falhas de conexão.
- Tratamento de dados inválidos recebidos pelo servidor.
- Encerramento das conexões após o processamento.

---

## 🛡️ Tratamento de Erros

O sistema implementa mecanismos de tratamento de erros para melhorar a estabilidade da comunicação.

### Cliente

- Entrada vazia.
- Entrada contendo valores que não são números inteiros.
- Falha ao estabelecer conexão com o servidor.
- Conexão interrompida durante a comunicação.
- Tempo limite de espera pela resposta do servidor.
- Interrupção manual da operação.

### Servidor

- Recebimento de dados inválidos.
- Falha na conversão dos dados recebidos para inteiros.
- Desconexão inesperada do cliente.
- Falhas durante o envio da resposta.
- Encerramento controlado do servidor através de interrupção manual.

---

## 🔮 Melhorias Futuras

- Implementação de interface gráfica utilizando Tkinter.
- Permitir a escolha entre diferentes algoritmos de ordenação.
- Implementação de ordenação decrescente.
- Comparação de desempenho entre Merge Sort e outros algoritmos.
- Medição do tempo de execução dos algoritmos.
- Implementação de um protocolo de comunicação com mensagens estruturadas.
- Utilização de delimitadores ou prefixos de tamanho para delimitar mensagens TCP.
- Implementação de limites para a quantidade de números recebidos.
- Comunicação entre computadores em redes diferentes.
- Implementação de testes automatizados.
- Registro de logs das operações realizadas.

---

## 👨‍💻 Integrantes

- Gabriel Pantalhão
- Eduardo Nicolau
- Caio Fernandes

---

## 📚 Disciplina

**Estrutura de Dados 2**

### Projeto Integrador

Sistema Cliente/Servidor para transmissão e ordenação de números inteiros utilizando sockets TCP, estruturas de dados, recursividade e o algoritmo Merge Sort.

---

## 🏆 Resultados do Projeto

O sistema demonstra, na prática, conceitos fundamentais de:

- Estrutura de Dados.
- Algoritmos de Ordenação.
- Divisão e Conquista.
- Recursividade.
- Redes de Computadores.
- Programação Concorrente.
- Comunicação Cliente/Servidor.
- Manipulação de Dados.
- Tratamento de Erros.
- Desenvolvimento de Aplicações Distribuídas.

O projeto constitui uma aplicação funcional capaz de receber, transmitir, processar e ordenar números inteiros através de uma arquitetura Cliente/Servidor.

A implementação permite compreender como algoritmos de ordenação podem ser utilizados em aplicações distribuídas, nas quais o processamento é realizado remotamente e os resultados são retornados ao cliente.
