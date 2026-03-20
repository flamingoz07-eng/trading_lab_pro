class BrokerSimulator:

    def __init__(self, commission=0.001):
        """
        commission = 0.001 = 0.1%
        """
        self.commission = commission


    def ejecutar_compra(self, price, size):

        coste = size * price
        comision = coste * self.commission
        total = coste + comision

        precio_real = price

        return precio_real, total


    def ejecutar_venta(self, price, size):

        valor = size * price
        comision = valor * self.commission
        total = valor - comision

        precio_real = price

        return precio_real, total