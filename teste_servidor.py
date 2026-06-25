from shared.socket_server import Servidor
from shared.message import Message

class TesteServidor(Servidor):
    def processar(self, request: Message) -> Message:
        print(f"Recebido: {request.to_json()}")
        return Message(action=request.action, payload={"echo": request.payload}, status="success")

s = TesteServidor(host="localhost", port=5000)
s.start() 