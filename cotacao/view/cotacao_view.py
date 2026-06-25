class CotacaoView:
    def exibir_cotacao(self, cotacoes: list[dict]):
        print("\n[Cotação] Cotações geradas:")
        for cotacao in cotacoes:
            print(f"  {cotacao['ativo']} - Preço: {cotacao['preco']} (TTL: {cotacao['ttl_ms']}ms)")

    def exibir_erro(self):
        print("\n[Cotação] Erro ao obter cotação. Tente novamente mais tarde.")

    def exibir_request(self, ativos: list):
        print(f"\n[Cotação] Requisição recebida: {ativos}")