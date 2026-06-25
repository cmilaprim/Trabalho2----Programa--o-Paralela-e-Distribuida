# Terminal 2 — teste_cotacao.py temporário
import sys
sys.path.append('.')

from shared.socket_cliente import Cliente
from shared.message import Message

client = Cliente("localhost", 5001)
response = client.send(Message(action="cotacao",payload={"ativos": ["ETH/USDT", "USD/BRL"]}))

print(f"Status: {response.status}")
print(f"Payload: {response.payload}")