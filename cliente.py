import socket

HOST = "127.0.0.1"  # altere para o IP do servidor se testar em outra máquina
PORT = 5000


def ler_numeros():
    while True:
        entrada = input("Digite os números separados por espaço: ").strip()
        if not entrada:
            print("Digite pelo menos um número.")
            continue

        try:
            numeros = [int(x) for x in entrada.split()]
            return " ".join(map(str, numeros))
        except ValueError:
            print("Entrada inválida. Digite apenas números inteiros separados por espaço.")


def main():
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        cliente.connect((HOST, PORT))

        mensagem = ler_numeros()
        cliente.sendall(mensagem.encode("utf-8"))

        cliente.settimeout(10)
        resposta = cliente.recv(4096).decode("utf-8").strip()

        if not resposta:
            print("O servidor encerrou a conexão sem responder.")
            return

        print(f"Números ordenados recebidos do servidor: {resposta}")

    except ConnectionRefusedError:
        print("Não foi possível conectar. Verifique se o servidor está rodando.")
    except (ConnectionResetError, BrokenPipeError, socket.timeout):
        print("Conexão perdida com o servidor.")
    except KeyboardInterrupt:
        print("\nOperação cancelada.")
    finally:
        cliente.close()


if __name__ == "__main__":
    main()