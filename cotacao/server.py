from shared.socket_server import Servidor
from shared.message import Message
from cotacao.controller.cotacao_controller import CotacaoController
from cotacao.view.cotacao_view import CotacaoView


class CotacaoServer(Servidor):
    def __init__(self, host: str, port: int, controller: CotacaoController):
        super().__init__(host, port)
        self.controller = controller
        self.view = CotacaoView()

    def processar(self, message: Message) -> Message:
        ativos = message.payload.get("ativos", [])
        self.view.exibir_request(ativos)

        cotacoes = self.controller.obter_cotacao(ativos)

        if cotacoes is None:
            self.view.exibir_erro()
            return Message(action="cotacao_response", payload={}, status="error", error="Falha ao gerar cotações")

        cotacoes_dict = []
        for cotacao in cotacoes:
            cotacoes_dict.append(cotacao.to_dict())
        self.view.exibir_cotacao(cotacoes_dict)
        return Message(action="cotacao_response", payload={"cotacoes": [q.to_dict() for q in cotacoes]}, status="success")