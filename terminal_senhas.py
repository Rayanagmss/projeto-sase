
import socket
import json


HOST = "127.0.0.1"
PORT = 5000


def iniciar_terminal():

    print("=" * 40)
    print("       TERMINAL DE SENHAS")
    print("=" * 40)

    try:
        with socket.create_connection((HOST, PORT)) as conexao:

            arquivo = conexao.makefile("r", encoding="utf-8")

            print("\nConectado ao servidor!\n")

            while True:

                print("1 - Gerar senha normal")
                print("2 - Gerar senha prioritaria")
                print("0 - Sair")

                opcao = input("\nEscolha uma opcao: ")

                if opcao == "1":
                    tipo = "N"

                elif opcao == "2":
                    tipo = "P"

                elif opcao == "0":
                    print("\nEncerrando terminal...")
                    break

                else:
                    print("\nOpcao invalida!\n")
                    continue

                dados = {
                    "acao": "gerar_senha",
                    "tipo": tipo
                }

                mensagem = json.dumps(dados) + "\n"

                conexao.sendall(mensagem.encode("utf-8"))

                resposta = arquivo.readline()

                if not resposta:
                    print("Conexao encerrada pelo servidor.")
                    break

                resultado = json.loads(resposta)

                if resultado["status"] == "sucesso":

                    print("\n------------------------------")
                    print("      SENHA GERADA!")
                    print("------------------------------")
                    print("Senha:", resultado["senha"])
                    print("Horario:", resultado["recebido_em"])
                    print("------------------------------\n")

                else:
                    print("\nErro:", resultado["mensagem"])

    except ConnectionRefusedError:
        print("\nNao foi possivel conectar ao servidor.")

    except OSError as erro:
        print("\nErro de comunicacao:", erro)


if __name__ == "__main__":
    iniciar_terminal()
