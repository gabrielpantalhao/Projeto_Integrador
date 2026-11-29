import socket
import threading

HOST = "0.0.0.0"  # aceita conexões locais e de outras máquinas na rede
PORT = 5000


def merge_sort(lista):
    if len(lista) <= 1:
        return lista

    meio = len(lista) // 2
    esquerda = merge_sort(lista[:meio])
    direita = merge_sort(lista[meio:])

    return intercalar(esquerda, direita)


def intercalar(esquerda, direita):
    resultado = []
    i = 0
    j = 0

    while i < len(esquerda) and j < len(direita):
        if esquerda[i] <= direita[j]:
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            j += 1

    resultado.extend(esquerda[i:])
    resultado.extend(direita[j:])
    return resultado


def atender_cliente(conn, addr):
    print(f"\nConectado a um cliente ({addr[0]}:{addr[1]}).")

    try:
        dados = conn.recv(4096).decode("utf-8").strip()
        if not dados:
            print(f"Cliente {addr[0]}:{addr[1]} desconectou sem enviar dados.")
            return

        numeros = [int(x) for x in dados.split()]
        print(f"Recebendo os números: {' '.join(map(str, numeros))}")

        print("Ordenando os números...")
        ordenados = merge_sort(numeros)

        resposta = " ".join(map(str, ordenados))
        conn.sendall(resposta.encode("utf-8"))
        print(f"Enviando números ordenados: {resposta}")

    except ValueError:
        print(f"Dados inválidos recebidos de {addr[0]}:{addr[1]}.")
    except (ConnectionResetError, BrokenPipeError):
        print(f"Conexão perdida inesperadamente com {addr[0]}:{addr[1]}.")
    finally:
        conn.close()


def main():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((HOST, PORT))
    servidor.listen()

    print(f"Servidor TCP aguardando conexões na porta {PORT}...")

    try:
        while True:
            conn, addr = servidor.accept()
            t = threading.Thread(target=atender_cliente, args=(conn, addr), daemon=True)
            t.start()
    except KeyboardInterrupt:
        print("\nServidor encerrado.")
    finally:
        servidor.close()


if __name__ == "__main__":
    main()