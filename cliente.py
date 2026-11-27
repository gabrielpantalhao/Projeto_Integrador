import socket
import json

HOST = "127.0.0.1"
PORT = 5000

ESTOQUE_MINIMO = 20

produtos = []

codigo_atual = 100


def menu():

    print("\n" + "=" * 60)
    print("      SISTEMA DE CONTROLE DE ESTOQUE")
    print("=" * 60)

    print("[1] Cadastrar Produto")
    print("[2] Listar Produtos")
    print("[3] Buscar Produto")
    print("[4] Processar Estoque")
    print("[5] Limpar Estoque")
    print("[6] Sair")


def cadastrar_produto():

    global codigo_atual

    nome = input("\nNome do produto: ").strip()

    if nome == "":
        print("\nNome inválido.")
        return

    for p in produtos:

        if p["nome"].lower() == nome.lower():

            print("\nProduto já cadastrado.")
            return

    try:

        quantidade = int(
            input("Quantidade: ")
        )

    except ValueError:

        print(
            "\nDigite apenas números."
        )

        return

    if quantidade < 0:

        print(
            "\nQuantidade não pode ser negativa."
        )

        return

    codigo_atual += 1

    produtos.append({

        "codigo": codigo_atual,
        "nome": nome,
        "quantidade": quantidade

    })

    print(
        "\nProduto cadastrado com sucesso!"
    )


def listar_produtos():

    if not produtos:

        print(
            "\nNenhum produto cadastrado."
        )

        return

    print("\n" + "=" * 60)
    print("ESTOQUE ATUAL")
    print("=" * 60)

    for p in produtos:

        alerta = ""

        if p["quantidade"] < ESTOQUE_MINIMO:

            alerta = " ⚠ ESTOQUE BAIXO"

        print(

            f"Cód: {p['codigo']} | "
            f"Produto: {p['nome']} | "
            f"Qtd: {p['quantidade']}"
            f"{alerta}"

        )


def buscar_produto():

    if not produtos:

        print(
            "\nNenhum produto cadastrado."
        )

        return

    nome = input(
        "\nDigite o nome do produto: "
    ).strip().lower()

    encontrado = False

    for p in produtos:

        if p["nome"].lower() == nome:

            print("\n" + "=" * 40)
            print("PRODUTO ENCONTRADO")
            print("=" * 40)

            print(
                f"Código: {p['codigo']}"
            )

            print(
                f"Nome: {p['nome']}"
            )

            print(
                f"Quantidade: {p['quantidade']}"
            )

            encontrado = True

            break

    if not encontrado:

        print(
            "\nProduto não encontrado."
        )


def limpar_estoque():

    if not produtos:

        print(
            "\nO estoque já está vazio."
        )

        return

    confirmacao = input(
        "\nDeseja apagar todos os produtos? (S/N): "
    ).upper()

    if confirmacao == "S":

        produtos.clear()

        print(
            "\nEstoque limpo com sucesso."
        )

    else:

        print(
            "\nOperação cancelada."
        )


def processar_estoque():

    if not produtos:

        print(
            "\nCadastre produtos primeiro."
        )

        return

    print("\nTipo de ordenação")

    print("[1] Crescente")
    print("[2] Decrescente")

    opcao = input(
        "Escolha: "
    ).strip()

    if opcao not in ["1", "2"]:

        print(
            "\nOpção inválida."
        )

        return

    crescente = opcao == "1"

    pacote = {

        "produtos": produtos,
        "crescente": crescente

    }

    cliente = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    try:

        cliente.connect(
            (HOST, PORT)
        )

        cliente.send(
            json.dumps(pacote).encode()
        )

        resposta = (
            cliente.recv(10000).decode()
        )

        resposta = json.loads(
            resposta
        )

        print("\n" + "=" * 60)
        print("ESTOQUE ORDENADO")
        print("=" * 60)

        for p in resposta["produtos"]:

            alerta = ""

            if p["quantidade"] < ESTOQUE_MINIMO:

                alerta = (
                    " ⚠ ESTOQUE BAIXO"
                )

            print(

                f"{p['codigo']} | "
                f"{p['nome']} | "
                f"{p['quantidade']}"
                f"{alerta}"

            )

        stats = resposta[
            "estatisticas"
        ]

        print("\n" + "=" * 60)
        print("ESTATÍSTICAS")
        print("=" * 60)

        print(
            f"Produtos cadastrados: "
            f"{stats['total_produtos']}"
        )

        print(
            f"Quantidade total em estoque: "
            f"{stats['quantidade_total']}"
        )

        print(
            f"Maior estoque: "
            f"{stats['maior']['nome']} "
            f"({stats['maior']['quantidade']})"
        )

        print(
            f"Menor estoque: "
            f"{stats['menor']['nome']} "
            f"({stats['menor']['quantidade']})"
        )

    except ConnectionRefusedError:

        print(
            "\nServidor não está em execução."
        )

    except json.JSONDecodeError:

        print(
            "\nErro ao interpretar resposta."
        )

    except Exception as erro:

        print(
            f"\nErro inesperado: {erro}"
        )

    finally:

        cliente.close()


while True:

    menu()

    opcao = input(
        "\nEscolha uma opção: "
    )

    if opcao == "1":

        cadastrar_produto()

    elif opcao == "2":

        listar_produtos()

    elif opcao == "3":

        buscar_produto()

    elif opcao == "4":

        processar_estoque()

    elif opcao == "5":

        limpar_estoque()

    elif opcao == "6":

        print("\nEncerrando sistema...")
        break

    else:

        print(
            "\nOpção inválida."
        )
