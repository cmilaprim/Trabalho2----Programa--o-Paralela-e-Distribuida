import socket
from shared.message import Message

class Cliente:
    def __init__(self, host:str, port:int, timeout:float = 5.0):
        self.host = host
        self.port = port
        self.timeout = timeout

    def send(self, message: Message) -> Message:
        cliente_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        cliente_socket.settimeout(self.timeout)
        try:
            cliente_socket.connect((self.host, self.port))
            cliente_socket.sendall(message.to_json().encode())
            data = cliente_socket.recv(4096)
            return Message.from_json(data.decode())
        finally:
            cliente_socket.close()