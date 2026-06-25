import socket
import threading
from abc import ABC, abstractmethod
from shared.message import Message

class Servidor(ABC):
    def __init__(self, host:str, port:int):
        self.host = host
        self.port = port
        self._server_socket = None
        self._running = False
    
    def start(self):
        self._server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self._server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self._server_socket.bind((self.host, self.port))
        self._server_socket.listen(5)
        self._running = True
        print(f"[{self.__class__.__name__}] Ouvindo em {self.host}:{self.port}")

        while self._running:
            try:
                conn, addr = self._server_socket.accept()
                t = threading.Thread(target=self._processar_connection, args=(conn, addr))
                t.daemon = True
                t.start()
            except OSError:
                break

    def _processar_connection(self, conn: socket.socket, addr):
        try:
            data = conn.recv(4096)
            if not data:
                return

            request = Message.from_json(data.decode())
            response = self.processar(request)
            conn.sendall(response.to_json().encode())
        except Exception as e:
            error_response = Message(
                action="error",
                payload={},
                status="error",
                error=str(e)
            )
            conn.sendall(error_response.to_json().encode())
        finally:
            conn.close()

    @abstractmethod
    def processar(self, message: Message) -> Message:
        # cada serviço implementa sua própria lógica aqui
        pass

    def stop(self):
        self._running = False
        if self._server_socket:
            self._server_socket.close()