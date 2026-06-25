class RiscoServer(Servidor):
    def __ini__(self, host: str, port:int, controller:RiscoController, view:RiscoView):
        super().__init__(host, port)
        self.controller = controller
        self.view = view