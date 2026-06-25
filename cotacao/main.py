import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from cotacao.server import CotacaoServer
from cotacao.controller.cotacao_controller import CotacaoController

HOST = "localhost"
PORT = 5001
sucesso_rate = 0.9  
latencia_ms = 100       
TTL_MS = 300   

if __name__ == "__main__":
    controller = CotacaoController(sucesso_rate=sucesso_rate, latencia_ms=latencia_ms, ttl_ms=TTL_MS)
    server = CotacaoServer(HOST, PORT, controller)
    server.start()