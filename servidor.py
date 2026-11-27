import socket
import json
import threading

HOST = "127.0.0.1"
PORT = 5000


def bubble_sort(produtos, crescente=True):

    produtos = produtos.copy()

    n = len(produtos)

    for i in range(n):

        for j in range(0, n - i - 1):

            troca = False

            if crescente:

                if produtos[j]["quantidade"] > produtos[j + 1]["quantidade"]:
                    troca = True

            else:

                if produtos[j]["quantidade"] < produtos[j + 1]["quantidade"]:
                    troca = True

            if troca:

                produtos[j], produtos[j + 1] = (
                    produtos[j + 1],
                    produtos[j]
                )

    return produtos


def gerar_estatisticas(produtos):

    if not produtos:

        return {

            "total_produtos": 0,
            "quantidade_total": 0,
            "maior": {
                "nome": "Nenhum",
                "quantidade": 0
            },
            "menor": {
                "nome": "Nenhum",
                "quantidade": 0
            }

        }

    total = sum(
        produto["quantidade"]
        for produto in produtos
    )

    maior = max(
        produtos,
        key=lambda x: x["quantidade"]
    )

    menor = min(
        produtos,
        key=lambda x: x["quantidade"]
    )

    return {

        "total_produtos": len(produtos),
        "quantidade_total": total,
        "maior": maior,
        "menor": menor

    }


def atender_cliente(conexao, endereco):

    print("\n" + "=" * 60)
    print(f"Cliente conectado: {endereco}")
    print("=" * 60)

    try:

        dados = conexao.recv(10000)

        if not dados:

            print(
                "Cliente desconectou."
            )

            return

        pacote = json.loads(
            dados.decode()
        )

        produtos = pacote[
            "produtos"
        ]

        crescente = pacote[
            "crescente"
        ]

        print("\nProdutos recebidos:")

        for p in produtos:

            print(

                f"Código: {p['codigo']} | "
                f"Produto: {p['nome']} | "
                f"Qtd: {p['quantidade']}"

            )

        print(
            "\nProcessando estoque..."
        )

        produtos_ordenados = bubble_sort(

            produtos,
            crescente

        )

        estatisticas = gerar_estatisticas(
            produtos_ordenados
        )

        resposta = {

            "produtos": produtos_ordenados,
            "estatisticas": estatisticas

        }

        conexao.send(

            json.dumps(
                resposta
            ).encode()

        )

        print(
            "\nResultado enviado com sucesso."
        )

    except json.JSONDecodeError:

        print(
            "\nErro: JSON inválido recebido."
        )

    except KeyError as erro:

        print(
            f"\nCampo ausente: {erro}"
        )

    except Exception as erro:

        print(
            f"\nErro inesperado: {erro}"
        )

    finally:

        conexao.close()

        print(
            f"Conexão encerrada: {endereco}"
        )


servidor = socket.socket(

    socket.AF_INET,
    socket.SOCK_STREAM

)

servidor.setsockopt(
    socket.SOL_SOCKET,
    socket.SO_REUSEADDR,
    1
)

servidor.bind(
    (HOST, PORT)
)

servidor.listen()

print("=" * 60)
print("SERVIDOR DE CONTROLE DE ESTOQUE")
print("=" * 60)
print(f"IP........: {HOST}")
print(f"PORTA.....: {PORT}")
print("STATUS....: ONLINE")
print("=" * 60)
print("Aguardando conexões...\n")


while True:

    try:

        conexao, endereco = (
            servidor.accept()
        )

        thread = threading.Thread(

            target=atender_cliente,

            args=(
                conexao,
                endereco
            )

        )

        thread.start()

    except KeyboardInterrupt:

        print(
            "\nServidor encerrado pelo usuário."
        )

        break

    except Exception as erro:

        print(
            f"\nErro no servidor: {erro}"
        )

servidor.close()