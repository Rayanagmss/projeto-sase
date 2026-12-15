
import socket
import socketserver
import json
from datetime import datetime
from collections import deque
from threading import Lock


HOST = "127.0.0.1"
PORT = 5000

# Filas de atendimento
fila_normal = deque()
fila_prioritaria = deque()

# Controle das senhas geradas
contador_normal = 0
contador_prioritario = 0

# Quantidade de senhas normais atendidas desde a última prioritária
normais_desde_prioritaria = 0

# Controle dos terminais de visualização
televisoes = []
lock = Lock()


def horario_atual():
    return datetime.now().astimezone().isoformat(timespec="microseconds")


def enviar(conexao, dados):
    mensagem = json.dumps(dados, ensure_ascii=False) + "\n"
    conexao.sendall(mensagem.encode("utf-8"))


def registrar_log(mensagem):
    print(f"[{horario_atual()}] {mensagem}")


def selecionar_senha():
    global normais_desde_prioritaria

    # Prioritária após duas normais, se houver
    if fila_prioritaria and (
        normais_desde_prioritaria >= 2 or not fila_normal
    ):
        senha = fila_prioritaria.popleft()
        normais_desde_prioritaria = 0
        return senha

    # Atende normal enquanto houver
    if fila_normal:
        senha = fila_normal.popleft()
        normais_desde_prioritaria += 1
        return senha

    # Caso só existam prioritárias
    if fila_prioritaria:
        senha = fila_prioritaria.popleft()
        normais_desde_prioritaria = 0
        return senha

    return None


def comunicar_televisoes(senha):

    for tv in televisoes[:]:
        try:
            enviado_tv_em = horario_atual()

            evento = {
                "status": "chamada",
                "senha": senha,
                "enviado_em": enviado_tv_em
            }

            mensagem = json.dumps(evento, ensure_ascii=False) + "\n"

            tv.sendall(mensagem.encode("utf-8"))

            registrar_log(
                f"Servidor enviou {senha} à TV em {enviado_tv_em}"
            )

        except OSError:
            televisoes.remove(tv)


class Atendimento(socketserver.StreamRequestHandler):

    def handle(self):
        conexao = self.request

        registrar_log("Novo terminal conectado.")

        while True:
            linha = self.rfile.readline()

            if not linha:
                break

            try:
                dados = json.loads(linha.decode("utf-8"))
                acao = dados.get("acao")

                # Terminal de senhas
                if acao == "gerar_senha":
                    self.gerar_senha(dados)

                # Terminal de atendimento
                elif acao == "proxima_senha":
                    self.chamar_senha(conexao)

                # Terminal de visualização
                elif acao == "conectar_tv":
                    with lock:
                        if conexao not in televisoes:
                            televisoes.append(conexao)

                    enviar(conexao, {
                        "status": "conectado",
                        "mensagem": "TV conectada ao servidor."
                    })

                    registrar_log("Terminal de visualização conectado.")

                else:
                    enviar(conexao, {
                        "status": "erro",
                        "mensagem": "Ação desconhecida."
                    })

            except (json.JSONDecodeError, UnicodeDecodeError):
                enviar(conexao, {
                    "status": "erro",
                    "mensagem": "Mensagem inválida."
                })

            except OSError:
                break

        with lock:
            if conexao in televisoes:
                televisoes.remove(conexao)

        registrar_log("Terminal desconectado.")

    def gerar_senha(self, dados):
        global contador_normal, contador_prioritario

        tipo = dados.get("tipo")

        with lock:
            if tipo == "N":
                contador_normal += 1
                senha = f"N{contador_normal}"
                fila_normal.append(senha)

            elif tipo == "P":
                contador_prioritario += 1
                senha = f"P{contador_prioritario}"
                fila_prioritaria.append(senha)

            else:
                enviar(self.request, {
                    "status": "erro",
                    "mensagem": "Tipo de senha inválido."
                })
                return

            recebido_em = horario_atual()

            registrar_log(
                f"Servidor recebeu {senha} do TS em {recebido_em}"
            )

            enviar(self.request, {
                "status": "sucesso",
                "senha": senha,
                "recebido_em": recebido_em
            })

    def chamar_senha(self, conexao):

        with lock:
            senha = selecionar_senha()

            if senha is None:
                enviar(conexao, {
                    "status": "vazio",
                    "mensagem": "Não existem senhas aguardando."
                })
                return

            # Registra e envia a senha ao atendente
            enviado_ta_em = horario_atual()

            evento_ta = {
                "status": "chamada",
                "senha": senha,
                "enviado_em": enviado_ta_em
            }

            enviar(conexao, evento_ta)

            registrar_log(
                f"Servidor enviou {senha} ao TA em {enviado_ta_em}"
            )

            # Envia a mesma senha para as televisões
            comunicar_televisoes(senha)

class Servidor(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


if __name__ == "__main__":

    print("=" * 45)
    print(" SISTEMA DE ATENDIMENTO POR SENHA ELETRÔNICA")
    print("=" * 45)
    print(f"Servidor iniciado em {HOST}:{PORT}")
    print("Aguardando conexões dos terminais...\n")

    with Servidor((HOST, PORT), Atendimento) as servidor:
        try:
            servidor.serve_forever()
        except KeyboardInterrupt:
            print("\nServidor encerrado.")
