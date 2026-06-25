import sys
import json
from pathlib import Path
import argparse

sys.path.insert(0, str(Path(__file__).parent.parent))

from cotacao.server import CotacaoServer
from cotacao.controller.cotacao_controller import CotacaoController

CONFIG_PATH = Path(__file__).parent.parent / 'config.json'
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--cotacao', type=str, required=True, help='cotacao1 ou cotacao2')
    args = parser.parse_args()

    with open(CONFIG_PATH, 'r') as f:
        config = json.load(f)[args.cotacao]

    controller = CotacaoController(sucesso_rate=config["sucesso_rate"], latencia_ms=config["latencia_ms"], ttl_ms=config["ttl_ms"])
    server = CotacaoServer(config["host"], config["port"], controller)
    server.start()