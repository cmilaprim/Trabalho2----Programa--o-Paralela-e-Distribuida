from shared.message import Message
from shared.socket_server import Servidor
from risco.controller.risco_controller import RiscoController
from risco.view.risco_view import RiscoView

class RiscoServer(Servidor):
    def __init__(self, host: str, port:int, controller:RiscoController):
        super().__init__(host, port)
        self.controller = controller
        self.view = RiscoView()
    
    def processar(self, message: Message) -> Message:
        cotacoes = message.payload.get("cotacoes", [])
        self.view.exibir_request(cotacoes)

        analise = self.controller.analisar_risco(cotacoes)

        if not analise.aprovado:
            self.view.exibir_negado(analise.motivo)
            mensagem = Message(action="risco_response", payload={"aprovado": False}, status="error", error=analise.motivo)
            return mensagem

        self.view.exibir_aprovado(analise.motivo)
        mensagem = Message(action="risco_response", payload={"aprovado": True}, status="success")
        return mensagem