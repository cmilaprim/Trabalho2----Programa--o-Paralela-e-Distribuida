class AnaliseRisco:
    def __init__(self, aprovado:bool, motivo:str):
        self.aprovado = aprovado
        self.motivo = motivo

    def to_dict(self):
        return {"aprovado": self.aprovado, "motivo": self.motivo}