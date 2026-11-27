import socket
import json


HOST = "127.0.0.1"
PORT = 5000


def bubble_sort(produtos):
    n = len(produtos)

    for i in range(n):
        for j in range(0, n - i - 1):

            if produtos[j]["quantidade"] > produtos[j + 1]["quantidade"]:

                produtos[j], produtos[j + 1] = (
                    produtos[j + 1],
                    produtos[j]
                )

    return produtos


servidor = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

servidor.bind((HOST, PORT))
servidor.listen()

print("=" * 50)
print("SERVIDOR DE CONTROLE DE ESTOQUE")
print(f"Servidor iniciado em {HOST}:{PORT}")
print("Aguardando conexões...")
print("=" * 50)

while True:

    conexao, endereco = servidor.accept()

    print(f"\nCliente conectado: {endereco}")

    dados = conexao.recv(4096).decode()

    produtos = json.loads(dados)

    print("\nProdutos recebidos:")

    for produto in produtos:
        print(
            f"{produto['nome']} - "
            f"{produto['quantidade']}"
        )

    print("\nOrdenando produtos...")

    produtos_ordenados = bubble_sort(produtos)

    resposta = json.dumps(produtos_ordenados)

    conexao.send(resposta.encode())

    print("Lista ordenada enviada.")

    conexao.close()

    print("Conexão encerrada.")