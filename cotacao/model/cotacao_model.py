import time

class Cotacao:
    def __init__(self, ativo:str, preco:float, ttl_ms:int):
        self.ativo = ativo
        self.preco = preco
        self.ttl_ms = ttl_ms
        self.criacao = time.time()
        
    def expirou(self) -> bool:
        decorrido_md = (time.time() - self.criacao) * 1000
        return decorrido_md >= self.ttl_ms
    
    def to_dict(self):
        return {"ativo": self.ativo, "preco": self.preco, "ttl_ms": self.ttl_ms, "criacao": self.criacao}
    
    @staticmethod
    def from_dict(data: dict):
        cotacao = Cotacao(ativo=data["ativo"], preco=data["preco"], ttl_ms=data["ttl_ms"])
        cotacao.criacao = data["criacao"]
        return cotacao