from shared.logger import Logger
class CotacaoView:
    def __init__(self):
        self.logger = Logger("cotacao")
        
    def exibir_cotacao(self, cotacoes: list[dict]):
        self.logger.info("Cotações geradas", {"cotacoes": cotacoes})
        for cotacao in cotacoes:
            self.logger.info("Cotação gerada", {"ativo": cotacao['ativo'], "preco": cotacao['preco'], "ttl_ms": cotacao['ttl_ms']})

    def exibir_erro(self):
        self.logger.erro("Erro ao obter cotação. Tente novamente mais tarde.")

    def exibir_request(self, ativos: list):
        self.logger.info("Requisição recebida", {"ativos": ativos})