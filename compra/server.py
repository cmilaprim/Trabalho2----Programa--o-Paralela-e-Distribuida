from shared.socket_server import Servidor
from shared.message import Message
from compra.controller.ordem_controller import CompraController
from compra.view.ordem_view import CompraView
from compra.model.ordem_model import Ordem


class CompraServer(Servidor):
    def __init__(self, host: str, port: int, controller: CompraController):
        super().__init__(host, port)
        self.controller = controller
        self.view = CompraView()

    def processar(self, message: Message) -> Message:
        ativo = message.payload.get("ativo")
        preco = message.payload.get("preco")
        acao = message.payload.get("acao")

        self.view.exibir_request(ativo, acao)

        ordem = Ordem(ativo=ativo, preco=preco, acao=acao)
        sucesso = self.controller.executar(ordem)

        if not sucesso:
            self.view.exibir_falha(ativo, acao)
            mensagem = Message( action="compra_response", payload={"sucesso": False}, status="error", error=f"Falha ao executar {acao} de {ativo}")
            return mensagem
        
        self.view.exibir_sucesso(ativo, acao)
        mensagem = Message(action="compra_response", payload={"sucesso": True}, status="success")
        return mensagem