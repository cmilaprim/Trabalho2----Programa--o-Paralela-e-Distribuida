# teste_cliente.py (temporário, só pra testar)
from shared.socket_cliente import Cliente
from shared.message import Message

client = Cliente("localhost", 5000)
response = client.send(Message(action="teste", payload={"valor": 123}))
print(f"Resposta: {response.payload}")