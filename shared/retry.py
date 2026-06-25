import time
from typing import Callable, Any

class Retry:
    def __init__(self, maximo_tentativas: int = 3, intervalo: float = 1.0):
        self.maximo_tentativas = maximo_tentativas
        self.intervalo = intervalo
    
    def executa(self, func:Callable, *args, **kwargs) -> Any:
        ultima_excecao = None
        for tentativa in range(1, self.maximo_tentativas + 1):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                ultima_excecao = e
                print(f"Tentativa {tentativa} falhou: {e}")
                if tentativa < self.maximo_tentativas:
                    print(f"Repetindo em {self.intervalo} segundos...")
                    time.sleep(self.intervalo)
        raise ultima_excecao