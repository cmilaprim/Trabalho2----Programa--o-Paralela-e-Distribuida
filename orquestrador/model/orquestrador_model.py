from enum import Enum
class EstadoTransacao(Enum):
    INICIADA = "INICIADA"
    COTACAO_OBTIDA = "COTACAO_OBTIDA"
    RISCO_APROVADO = "RISCO_APROVADO"
    ATIVO1_COMPRADO = "ATIVO1_COMPRADO"
    CONCLUIDA = "CONCLUIDA"
    ABORTADA = "ABORTADA"


class Orquestrador:
    def __init__(self, ordem_id: str, ativos: list):
        self.ordem_id = ordem_id
        self.ativos = ativos
        self.estado = EstadoTransacao.INICIADA
        self.cotacoes = []

    def to_dict(self):
        return {"ordem_id": self.ordem_id, "ativos": self.ativos, "estado": self.estado.value, "cotacoes": self.cotacoes}