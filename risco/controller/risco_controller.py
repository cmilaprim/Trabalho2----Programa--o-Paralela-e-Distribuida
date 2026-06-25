import random 
import time
from risco.model.risco_model import AnaliseRisco
class RiscoController:
    def __init__(self, sucesso_rate:float, latencia_ms:int):
        self.sucesso_rate = sucesso_rate
        self.latencia_ms = latencia_ms
    
    def analisar_risco(self, cotacoes: list) -> AnaliseRisco:
        time.sleep(self.latencia_ms / 1000)
        
        if random.random() > self.sucesso_rate:
            analise_risco = AnaliseRisco(aprovado=False, motivo="Risco elevado")
            return analise_risco
        
        analise_risco = AnaliseRisco(aprovado=True, motivo="Risco aceitável")
        return analise_risco