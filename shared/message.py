import json
class Message:
    def __init__(self, action:str, payload:dict, status:str="success", error:str = None):
        self.action = action
        self.payload = payload
        self.status = status
        self.error = error

    def to_json(self):
        return json.dumps({"action": self.action, "payload": self.payload, "status": self.status, "error": self.error})

    def is_ok(self) -> bool:
        return self.status == "success"

    @staticmethod
    def from_json(json_str):
        objeto_mensagem = json.loads(json_str)
        return Message(
            action=objeto_mensagem.get("action"),
            payload=objeto_mensagem.get("payload"),
            status=objeto_mensagem.get("status"),
            error=objeto_mensagem.get("error")
        )