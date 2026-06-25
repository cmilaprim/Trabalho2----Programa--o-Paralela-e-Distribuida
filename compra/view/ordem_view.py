from shared.logger import Logger

class CompraView:
    def __init__(self):
        self.logger = Logger("compra")

    def exibir_request(self, ativo: str, acao: str):
        self.logger.info("Requisição recebida", {"ativo": ativo, "acao": acao})

    def exibir_sucesso(self, ativo: str, acao: str):
        self.logger.info("Operação realizada com sucesso", {"ativo": ativo, "acao": acao})

    def exibir_falha(self, ativo: str, acao: str):
        self.logger.erro("Operação falhou", {"ativo": ativo, "acao": acao})