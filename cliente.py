import socket
import json


HOST = "127.0.0.1"
PORT = 5000

produtos = []


def cadastrar_produto():

    nome = input("\nNome do produto: ")

    quantidade = int(
        input("Quantidade em estoque: ")
    )

    produtos.append({
        "nome": nome,
        "quantidade": quantidade
    })

    print("Produto cadastrado com sucesso!")


def listar_produtos():

    if len(produtos) == 0:
        print("\nNenhum produto cadastrado.")
        return

    print("\nPRODUTOS CADASTRADOS")

    for i, produto in enumerate(produtos):

        print(
            f"{i+1}. "
            f"{produto['nome']} - "
            f"{produto['quantidade']}"
        )


def enviar_servidor():

    if len(produtos) == 0:

        print("\nCadastre produtos primeiro!")

        return

    cliente = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    try:

        cliente.connect((HOST, PORT))

        cliente.send(
            json.dumps(produtos).encode()
        )

        resposta = cliente.recv(4096).decode()

        produtos_ordenados = json.loads(resposta)

        print("\nESTOQUE ORDENADO")

        for i, produto in enumerate(produtos_ordenados):

            print(
                f"{i + 1}° "
                f"{produto['nome']} - "
                f"{produto['quantidade']}"
            )

    except ConnectionRefusedError:

        print("\nServidor não encontrado!")

    finally:

        cliente.close()


while True:

    print("\n" + "=" * 50)
    print("SISTEMA DE CONTROLE DE ESTOQUE")
    print("=" * 50)

    print("1 - Cadastrar Produto")
    print("2 - Listar Produtos")
    print("3 - Enviar ao Servidor")
    print("4 - Sair")

    opcao = input("\nEscolha uma opção: ")

    if opcao == "1":

        cadastrar_produto()

    elif opcao == "2":

        listar_produtos()

    elif opcao == "3":

        enviar_servidor()

    elif opcao == "4":

        print("\nSistema encerrado.")
        break

    else:

        print("\nOpção inválida!")