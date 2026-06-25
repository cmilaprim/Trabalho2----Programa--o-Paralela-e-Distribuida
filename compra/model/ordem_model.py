class Ordem:
    def __init__(self, ativo: str, preco: float, acao: str):
        self.ativo = ativo
        self.preco = preco
        self.acao = acao 

    def to_dict(self):
        return {"ativo": self.ativo, "preco": self.preco, "acao": self.acao}

    def from_dict(self, data: dict):
        return Ordem(ativo=data["ativo"], preco=data["preco"], acao=data["acao"])