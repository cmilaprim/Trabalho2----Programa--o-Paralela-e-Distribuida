import os
import json
from datetime import datetime


class Logger:
    def __init__(self, nome: str, pasta: str = "logs"):
        self.nome = nome
        self.pasta = pasta
        os.makedirs(pasta, exist_ok=True)
        self.arquivo = os.path.join(pasta, f"{nome}.log")

    def escrever(self, nivel: str, mensagem: str, dados: dict = None):
        registro = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3],
            "nivel": nivel,
            "servico": self.nome,
            "mensagem": mensagem,
        }
        if dados:
            registro["dados"] = dados

        linha = json.dumps(registro, ensure_ascii=False)

        with open(self.arquivo, 'a', encoding='utf-8') as f:
            f.write(linha + "\n")

        print(f"[{registro['timestamp']}] [{self.nome}] [{nivel}] {mensagem}")

    def info(self, mensagem: str, dados: dict = None):
        self.escrever("INFO", mensagem, dados)

    def erro(self, mensagem: str, dados: dict = None):
        self.escrever("ERRO", mensagem, dados)

    def aviso(self, mensagem: str, dados: dict = None):
        self.escrever("AVISO", mensagem, dados)