from shared.logger import Logger
    
class OrquestradorView:
    def __init__(self):
        self.logger = Logger("orquestrador")

    def exibir_inicio(self, ordem_id: str, ativos: list):
        print(f"\n{'='*50}")
        self.logger.info("Iniciando ordem", {"ordem_id": ordem_id})
        self.logger.info("Ativos", {"ativos": ativos})

    def exibir_estado(self, estado: str):
        self.logger.info(f"[Orquestrador] Estado: {estado}")

    def exibir_sucesso(self, ordem_id: str):
        self.logger.info("Ordem concluída com sucesso", {"ordem_id": ordem_id})

    def exibir_abortada(self, ordem_id: str, motivo: str):
        self.logger.erro("Ordem abortada", {"ordem_id": ordem_id, "motivo": motivo})

    def exibir_compensacao(self, ativo: str):
        self.logger.aviso(f"[Orquestrador] Compensando — vendendo {ativo}")

    def exibir_ttl_expirado(self):
        self.logger.erro("[Orquestrador] TTL expirado — abortando operação")
    
    def exibir_cotacoes(self, cotacoes: list):
        self.logger.info("[Orquestrador] Cotações recebidas:")
        for c in cotacoes:
            self.logger.info(f"  {c.ativo}: ${c.preco} (TTL: {c.ttl_ms}ms)")

    def exibir_risco_aprovado(self, motivo: str):
        self.logger.info(f"[Orquestrador] Risco aprovado — {motivo}")

    def exibir_compra_realizada(self, ativo: str, preco: float):
        self.logger.info(f"[Orquestrador] Compra realizada — {ativo} por ${preco}")