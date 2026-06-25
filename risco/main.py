import json
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from risco.server import RiscoServer
from risco.controller.risco_controller import RiscoController

CONFIG_PATH = Path(__file__).parent.parent / 'config.json'

if __name__ == "__main__":
    with open(CONFIG_PATH, 'r') as f:
        config = json.load(f)["risco"]  

    controller = RiscoController(sucesso_rate=config["sucesso_rate"], latencia_ms=config["latencia_ms"])
    server = RiscoServer(config["host"], config["port"], controller)
    server.start()