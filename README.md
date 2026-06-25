# Trabalho 2 - Programação Distribuída
**INE 5645 - Programação Paralela e Distribuída**

---

## Descrição

Protótipo de sistema de trading automatizado que simula o fluxo de compra de dois ativos financeiros (ETH/USDT e USD/BRL) utilizando comunicação distribuída via sockets Berkeley e padrões de projeto para sistemas distribuídos.

---

## Arquitetura

O sistema é composto por 5 processos independentes:

| Processo | Porta | Responsabilidade |
|---|---|---|
| Cotação ETH/USDT | 5001 | Gera preço do ETH/USDT com TTL |
| Cotação USD/BRL | 5004 | Gera preço do USD/BRL com TTL |
| Risco | 5002 | Analisa e aprova/nega a operação |
| Compra | 5003 | Executa compra e venda de ativos |
| Orquestrador | — | Coordena os outros via SAGA + Scatter/Gather |

---

## Padrões de Projeto Implementados

- **SAGA** — Orquestração de transações distribuídas com compensação (orquestrador)
- **Request-Reply** — Toda comunicação entre processos (shared/socket_cliente.py + shared/socket_server.py)
- **Retry** — Tentativas automáticas em caso de falha de conexão (shared/retry.py)
- **Scatter/Gather** — Cotações dos dois ativos buscadas em paralelo e agregadas (orquestrador)
---

## Estrutura de Pastas

```
Trabalho2/
├── config.json              ← configuração centralizada
├── README.md
├── shared/
│   ├── message.py           ← estrutura de mensagem
│   ├── socket_server.py     ← servidor TCP genérico (classe base)
│   ├── socket_cliente.py    ← cliente TCP genérico
│   ├── retry.py             ← padrão Retry
│   └── logger.py            ← logger centralizado
├── cotacao/
│   ├── model/cotacao_model.py
│   ├── view/cotacao_view.py
│   ├── controller/cotacao_controller.py
│   ├── server.py
│   └── main.py
├── risco/
│   ├── model/risco_model.py
│   ├── view/risco_view.py
│   ├── controller/risco_controller.py
│   ├── server.py
│   └── main.py
├── compra/
│   ├── model/ordem_model.py
│   ├── view/compra_view.py
│   ├── controller/compra_controller.py
│   ├── server.py
│   └── main.py
├── orquestrador/
│   ├── model/orquestrador_model.py
│   ├── view/orquestrador_view.py
│   ├── controller/orquestrador_controller.py
│   └── main.py
└── logs/                    ← gerado automaticamente
    ├── cotacao.log
    ├── risco.log
    ├── compra.log
    └── orquestrador.log
```

---

## Pré-requisitos

- Python 3.10 ou superior
- Sem dependências externas — apenas bibliotecas padrão do Python

---

## Configuração

Todas as configurações estão centralizadas em `config.json` na raiz do projeto:

```json
{
    "ordens": 5,
    "ativos": ["ETH/USDT", "USD/BRL"],
    "cotacao1": {
        "host": "localhost",
        "port": 5001,
        "ativo": "ETH/USDT",
        "sucesso_rate": 0.9,
        "latencia_ms": 100,
        "ttl_ms": 300
    },
    "cotacao2": {
        "host": "localhost",
        "port": 5004,
        "ativo": "USD/BRL",
        "sucesso_rate": 0.9,
        "latencia_ms": 100,
        "ttl_ms": 300
    },
    "risco": {
        "host": "localhost",
        "port": 5002,
        "sucesso_rate": 0.8,
        "latencia_ms": 150
    },
    "compra": {
        "host": "localhost",
        "port": 5003,
        "sucesso_rate": 0.8,
        "latencia_ms": 100
    },
    "retry": {
        "maximo_tentativas": 3,
        "intervalo": 0.5
    }
}
```

| Parâmetro | Descrição |
|---|---|
| `ordens` | Quantidade de ordens que o orquestrador vai processar |
| `sucesso_rate` | Probabilidade de sucesso do serviço (0.0 a 1.0) |
| `latencia_ms` | Tempo de processamento simulado em milissegundos |
| `ttl_ms` | Tempo de vida da cotação em milissegundos |
| `retry.maximo_tentativas` | Número máximo de tentativas em caso de falha de conexão |
| `retry.intervalo` | Tempo de espera entre tentativas em segundos |

---
## Como Executar

Abra **5 terminais** na raiz do projeto e execute cada comando em um terminal separado, nessa ordem:

**Terminal 1 — Cotação ETH/USDT (porta 5001):**
```bash
python cotacao/main.py --cotacao cotacao1
```

**Terminal 2 — Cotação USD/BRL (porta 5004):**
```bash
python cotacao/main.py --cotacao cotacao2
```

**Terminal 3 — Sistema de Risco:**
```bash
python risco/main.py
```

**Terminal 4 — Sistema de Compra:**
```bash
python compra/main.py
```

**Terminal 5 — Orquestrador (inicia o fluxo):**
```bash
python orquestrador/main.py
```

Os servidores (cotação, risco, compra) ficam rodando indefinidamente. O orquestrador processa o número de ordens definido em `config.json` e termina.

---

## Como Simular Cenários de Falha

### Cenário 1 — Sucesso completo
Configuração padrão do `config.json` com `sucesso_rate` alto para todos os serviços.

### Cenário 2 — TTL expirado
No `config.json`, reduza o TTL e aumente a latência do risco:
```json
"cotacao1": { "ttl_ms": 1 },
"cotacao2": { "ttl_ms": 1 },
"risco": { "latencia_ms": 500 }
```

### Cenário 3 — Falha na compra do Ativo 2 com compensação SAGA
No `config.json`, reduza a taxa de sucesso da compra:
```json
"compra": { "sucesso_rate": 0.1 }
```

### Cenário 4 — Demonstração do Retry
Com o orquestrador rodando, derrube um dos servidores de cotação com `Ctrl+C`. O orquestrador vai tentar reconectar automaticamente o número de vezes definido em `retry.maximo_tentativas`.

### Cenário 5 — Demonstração do Scatter/Gather
Os dois servidores de cotação são sempre chamados em paralelo. Para visualizar, observe nos logs que o Gather conclui em ~100ms mesmo buscando dois ativos simultaneamente — metade do tempo que levaria sequencialmente.

---

## Logs

Todos os eventos são registrados automaticamente na pasta `logs/`, um arquivo por serviço, no formato JSON:

```json
{"timestamp": "2026-06-25 12:34:02.553", "nivel": "INFO", "servico": "orquestrador", "mensagem": "Scatter/Gather — buscando cotações em paralelo..."}
{"timestamp": "2026-06-25 12:34:02.566", "nivel": "INFO", "servico": "orquestrador", "mensagem": "Gather — agregando respostas..."}
{"timestamp": "2026-06-25 12:34:02.931", "nivel": "INFO", "servico": "orquestrador", "mensagem": "Ordem concluída com sucesso"}
```

Os níveis de log são `INFO`, `AVISO` e `ERRO`.
