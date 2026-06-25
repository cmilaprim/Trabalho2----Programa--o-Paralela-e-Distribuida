import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))
from compra.server import CompraServer
from compra.controller.ordem_controller import CompraController

CONFIG_PATH = Path(__file__).parent.parent / 'config.json'

if __name__ == "__main__":
    with open(CONFIG_PATH, 'r') as f:
        config = json.load(f)["compra"]  

    controller = CompraController(sucesso_rate=config["sucesso_rate"], latencia_ms=config["latencia_ms"])
    server = CompraServer(config["host"], config["port"], controller)
    server.start()