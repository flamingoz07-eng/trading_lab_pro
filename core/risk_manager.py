class RiskManager:

    def __init__(self, capital, risk_per_trade=0.01):
        """
        capital: capital actual
        risk_per_trade: porcentaje de riesgo por operación
        0.01 = 1%
        """

        self.capital = capital
        self.risk_per_trade = risk_per_trade


    def calcular_tamano_posicion(self, stop_loss):

        riesgo_maximo = self.capital * self.risk_per_trade

        size = riesgo_maximo / stop_loss

        return int(size)


    def actualizar_capital(self, nuevo_capital):

        self.capital = nuevo_capital