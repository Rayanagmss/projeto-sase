
import socket
import json


HOST = "127.0.0.1"
PORT = 5000


def iniciar_atendimento():

    print("=" * 40)
    print("       TERMINAL DE ATENDIMENTO")
    print("=" * 40)

    try:
        with socket.create_connection((HOST, PORT)) as conexao:

            arquivo = conexao.makefile("r", encoding="utf-8")

            print("\nConectado ao servidor!\n")

            while True:

                print("1 - Chamar proxima senha")
                print("0 - Sair")

                opcao = input("\nEscolha uma opcao: ")

                if opcao == "1":

                    dados = {
                        "acao": "proxima_senha"
                    }

                    mensagem = json.dumps(dados) + "\n"

                    conexao.sendall(mensagem.encode("utf-8"))

                    resposta = arquivo.readline()

                    if not resposta:
                        print("\nConexao encerrada pelo servidor.")
                        break

                    resultado = json.loads(resposta)

                    if resultado["status"] == "chamada":

                        print("\n================================")
                        print("      PROXIMO ATENDIMENTO")
                        print("================================")
                        print("Senha:", resultado["senha"])
                        print("Horario:", resultado["enviado_em"])
                        print("================================\n")

                    elif resultado["status"] == "vazio":

                        print("\n" + resultado["mensagem"] + "\n")

                    else:

                        print("\nErro:", resultado.get("mensagem"))

                elif opcao == "0":

                    print("\nEncerrando terminal de atendimento...")
                    break

                else:

                    print("\nOpcao invalida! Tente novamente.\n")

    except ConnectionRefusedError:

        print("\nNao foi possivel conectar ao servidor.")

    except OSError as erro:

        print("\nErro de comunicacao:", erro)


if __name__ == "__main__":
    iniciar_atendimento()
