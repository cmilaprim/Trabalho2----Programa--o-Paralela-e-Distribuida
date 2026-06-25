import random
import time
from cotacao.model.cotacao_model import Cotacao

class CotacaoController:
    def __init__(self, sucesso_rate:float, latencia_ms: int, ttl_ms: int):
        self.sucesso_rate = sucesso_rate
        self.latencia_ms = latencia_ms
        self.ttl_ms = ttl_ms
    
    def obter_cotacao(self, ativo:list) -> list | None:
        if random.random() > self.sucesso_rate:
            return None
        cotacoes = []
        for a in ativo:
            preco = self._simular_preco(a)
            cotacoes.append(Cotacao(ativo=a, preco=preco, ttl_ms=self.ttl_ms))
        return cotacoes

    def _simular_preco(self, ativo:str) -> float:
        base_precos = {
            "ETH/USDT": 1300.00,
            "USD/BRL": 5.00
        }
        base = base_precos.get(ativo, 100.00)
        variacao = random.uniform(-0.05, 0.05)
        return round(base * (1 + variacao), 2)