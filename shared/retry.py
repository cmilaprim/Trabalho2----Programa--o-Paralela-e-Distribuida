import time
from typing import Callable, Any

class Retry:
    def __init__(self, maximo_tentativas: int = 3, intervalo: float = 1.0):
        self.maximo_tentativas = maximo_tentativas
        self.intervalo = intervalo

    def executa(self, func: Callable, *args, **kwargs) -> Any:
        ultima_excecao = None

        for tentativa in range(1, self.maximo_tentativas + 1):
            try:
                resultado = func(*args, **kwargs)
                if tentativa > 1:
                    print(f"[Retry] Sucesso na tentativa {tentativa}!")
                return resultado
            except Exception as e:
                ultima_excecao = e
                print(f"[Retry] Tentativa {tentativa}/{self.maximo_tentativas} falhou: {e}")
                if tentativa < self.maximo_tentativas:
                    print(f"[Retry] Aguardando {self.intervalo}s antes de tentar novamente...")
                    time.sleep(self.intervalo)

        print(f"[Retry] Todas as tentativas esgotadas!")
        raise ultima_excecao