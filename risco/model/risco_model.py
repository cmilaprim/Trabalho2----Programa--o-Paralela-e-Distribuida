class AnaliseRisco:
    def __init__(self, aprovado:bool, motivo:str):
        self.aprovador = aprovado
        self.motivo = motivo
        
    def to_dict(self):
        return {
            "aprovador": self.aprovador,
            "motivo": self.motivo
        }