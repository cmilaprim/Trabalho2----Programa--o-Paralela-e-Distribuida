import json
import time
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from orquestrador.controller.orquestrador_controller import OrquestradorController

CONFIG_PATH = Path(__file__).parent.parent / 'config.json'

if __name__ == "__main__":
    with open(CONFIG_PATH, 'r') as f:
        config = json.load(f)
    
    controller = OrquestradorController(config)

    total_ordens = config["ordens"]
    print(f"\n[Orquestrador] Processando {total_ordens} ordens...")

    for i in range(total_ordens):
        print(f"\n[Orquestrador] Ordem {i+1} de {total_ordens}")
        controller.executar_ordem()
        time.sleep(2)  