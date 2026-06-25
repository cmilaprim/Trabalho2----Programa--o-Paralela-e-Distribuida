from shared.logger import Logger
class RiscoView:
    def __init__(self):
        self.logger = Logger("risco")
        
    def exibir_request(self, cotacoes: list):
        self.logger.info("Análise solicitada", {"cotacoes": cotacoes})

    def exibir_aprovado(self, motivo: str):
        self.logger.info("Operação APROVADA", {"motivo": motivo})

    def exibir_negado(self, motivo: str):
        self.logger.erro("Operação NEGADA", {"motivo": motivo})