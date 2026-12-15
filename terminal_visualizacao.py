
import socket
import json


HOST = "127.0.0.1"
PORT = 5000


def iniciar_visualizacao():

    print("=" * 45)
    print("       TERMINAL DE VISUALIZACAO")
    print("=" * 45)

    try:
        with socket.create_connection((HOST, PORT)) as conexao:

            arquivo = conexao.makefile("r", encoding="utf-8")

            # Solicita conexão como terminal de visualização
            dados = {
                "acao": "conectar_tv"
            }

            mensagem = json.dumps(dados) + "\n"
            conexao.sendall(mensagem.encode("utf-8"))

            resposta = arquivo.readline()

            if not resposta:
                print("Servidor encerrou a conexão.")
                return

            resultado = json.loads(resposta)

            if resultado["status"] != "conectado":
                print("Não foi possível conectar à TV.")
                return

            print("\nTV conectada ao servidor!")
            print("Aguardando chamadas...\n")

            while True:

                resposta = arquivo.readline()

                if not resposta:
                    print("Conexão encerrada pelo servidor.")
                    break

                resultado = json.loads(resposta)

                if resultado["status"] == "chamada":

                    print("\n" + "=" * 45)
                    print("             ATENCAO!")
                    print("=" * 45)
                    print("\n")
                    print("          SENHA:", resultado["senha"])
                    print("\n")
                    print("       DIRIJA-SE AO ATENDIMENTO")
                    print("\n")
                    print("Horario:", resultado["enviado_em"])
                    print("=" * 45)

    except ConnectionRefusedError:
        print("\nNão foi possível conectar ao servidor.")

    except OSError as erro:
        print("\nErro de comunicação:", erro)


if __name__ == "__main__":
    iniciar_visualizacao()
