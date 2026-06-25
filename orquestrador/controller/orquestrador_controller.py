import uuid
import threading
from cotacao.model.cotacao_model import Cotacao
from orquestrador.model.orquestrador_model import EstadoTransacao, Orquestrador
from orquestrador.view.orquestrador_view import OrquestradorView
from shared.socket_cliente import Cliente
from shared.message import Message
from shared.retry import Retry


class OrquestradorController:
    def __init__(self, config: dict):
        self.ativos = config["ativos"]
        self.retry = Retry(maximo_tentativas=config["retry"]["maximo_tentativas"], intervalo=config["retry"]["intervalo"])
        self.view = OrquestradorView()

        self.cliente_cotacao1 = Cliente(config["cotacao1"]["host"], config["cotacao1"]["port"])
        self.cliente_cotacao2 = Cliente(config["cotacao2"]["host"], config["cotacao2"]["port"])
        self.cliente_risco = Cliente(config["risco"]["host"], config["risco"]["port"])
        self.cliente_compra = Cliente(config["compra"]["host"],config["compra"]["port"])

    def executar_ordem(self):
        ordem_id = str(uuid.uuid4())[:8] 
        transacao = Orquestrador(ordem_id=ordem_id, ativos=self.ativos)
        self.view.exibir_inicio(ordem_id, self.ativos)

        cotacoes = self.obter_cotacao(transacao)
        if cotacoes is None:
            return

        aprovado = self.verificar_risco(transacao, cotacoes)
        if not aprovado:
            return

        comprou_ativo1 = self.comprar_ativo(transacao, cotacoes[0])
        if not comprou_ativo1:
            return

        comprou_ativo2 = self.comprar_ativo(transacao, cotacoes[1])
        if not comprou_ativo2:
            self.compensar(cotacoes[0])
            transacao.estado = EstadoTransacao.ABORTADA
            self.view.exibir_abortada(ordem_id, "Falha na compra do ativo 2")
            return

        transacao.estado = EstadoTransacao.CONCLUIDA
        self.view.exibir_sucesso(ordem_id)
        
    def obter_cotacao(self, transacao: Orquestrador):
        self.view.exibir_estado("Scatter/Gather — buscando cotações em paralelo...")

        resultados = [None, None]
        erros = [None, None]

        clientes = [self.cliente_cotacao1, self.cliente_cotacao2]
        ativos = self.ativos

        def buscar(indice, ativo, cliente):
            try:
                response = self.retry.executa(
                    cliente.send,Message(action="cotar", payload={"ativos": [ativo]}))
                resultados[indice] = response
            except Exception as e:
                erros[indice] = e

        threads = []
        for i in range(len(ativos)):
            t = threading.Thread(target=buscar, args=(i, ativos[i], clientes[i]))
            threads.append(t)
            t.start()

        for t in threads:
            t.join()

        self.view.exibir_estado("Gather — agregando respostas...")

        for i, erro in enumerate(erros):
            if erro:
                self.view.exibir_abortada(transacao.ordem_id, f"Cotação de {ativos[i]} falhou: {erro}")
                transacao.estado = EstadoTransacao.ABORTADA
                return None

        for i, response in enumerate(resultados):
            if not response.is_ok():
                self.view.exibir_abortada(transacao.ordem_id, f"Cotação de {ativos[i]} retornou erro")
                transacao.estado = EstadoTransacao.ABORTADA
                return None

        cotacoes = []
        for response in resultados:
            for c in response.payload.get("cotacoes", []):
                cotacoes.append(Cotacao.from_dict(c))

        transacao.cotacoes = cotacoes
        transacao.estado = EstadoTransacao.COTACAO_OBTIDA
        self.view.exibir_cotacoes(cotacoes)
        return cotacoes

    def verificar_risco(self, transacao: Orquestrador, cotacoes: list):
        for cotacao in cotacoes:
            if cotacao.expirou():
                self.view.exibir_ttl_expirado()
                transacao.estado = EstadoTransacao.ABORTADA
                return False

        self.view.exibir_estado("Verificando risco...")

        cotacoes_dict = []
        for c in cotacoes:
            cotacoes_dict.append(c.to_dict())

        try:
            mensagem = Message(action="analisar", payload={"cotacoes": cotacoes_dict})
            response = self.retry.executa(self.cliente_risco.send, mensagem)
        except Exception as e:
            self.view.exibir_abortada(transacao.ordem_id, f"Risco falhou: {e}")
            transacao.estado = EstadoTransacao.ABORTADA
            return False

        if not response.is_ok():
            self.view.exibir_abortada(transacao.ordem_id, "Risco negou operação")
            transacao.estado = EstadoTransacao.ABORTADA
            return False

        transacao.estado = EstadoTransacao.RISCO_APROVADO
        self.view.exibir_risco_aprovado(response.payload.get("motivo", ""))
        return True

    def comprar_ativo(self, transacao: Orquestrador, cotacao: Cotacao):
        if cotacao.expirou():
            self.view.exibir_ttl_expirado()
            transacao.estado = EstadoTransacao.ABORTADA
            return False

        self.view.exibir_estado(f"Comprando {cotacao.ativo}...")

        try:
            mensagem = Message(action="comprar", payload={"ativo": cotacao.ativo,"preco": cotacao.preco,"acao": "comprar"})
            response = self.retry.executa(self.cliente_compra.send, mensagem)
        except Exception as e:
            self.view.exibir_abortada(transacao.ordem_id, f"Compra falhou: {e}")
            transacao.estado = EstadoTransacao.ABORTADA
            return False

        if not response.is_ok():
            self.view.exibir_abortada(transacao.ordem_id, f"Falha na compra de {cotacao.ativo}")
            transacao.estado = EstadoTransacao.ABORTADA
            return False

        transacao.estado = EstadoTransacao.ATIVO1_COMPRADO
        self.view.exibir_compra_realizada(cotacao.ativo, cotacao.preco)
        return True

    def compensar(self, cotacao: Cotacao):
        self.view.exibir_compensacao(cotacao.ativo)
        try:
            mensagem = Message(action="compensar", payload={"ativo": cotacao.ativo, "preco": cotacao.preco, "acao": "sell"})
            self.retry.executa(self.cliente_compra.send, mensagem)
        except Exception as e:
            print(f"[Orquestrador] Falha na compensação: {e}")