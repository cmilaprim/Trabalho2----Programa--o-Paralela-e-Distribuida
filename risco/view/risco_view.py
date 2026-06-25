class RiscoView:
    def exibir_request(self, cotacoes: list):
        print(f"\n[Risco] Análise solicitada para {len(cotacoes)} ativo(s)")

    def exibir_aprovado(self, motivo: str):
        print(f"[Risco] Operação APROVADA — {motivo}")

    def exibir_negado(self, motivo: str):
        print(f"[Risco] Operação NEGADA — {motivo}")