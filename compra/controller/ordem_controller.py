import random
import time
from compra.model.ordem_model import Ordem


class CompraController:
    def __init__(self, sucesso_rate: float, latencia_ms: int):
        self.sucesso_rate = sucesso_rate
        self.latencia_ms = latencia_ms

    def executar(self, ordem: Ordem) -> bool:
        time.sleep(self.latencia_ms / 1000)
        if random.random() > self.sucesso_rate:
            return False
        return True