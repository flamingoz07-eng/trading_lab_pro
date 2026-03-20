class BrokerSimulator:

    def __init__(self, commission=0.001, slippage=0.0002):
        """
        commission = comisión por trade (0.001 = 0.1%)
        slippage = deslizamiento del precio
        """
        self.commission = commission
        self.slippage = slippage


    def ejecutar_compra(self, precio, size):
        """
        Simula ejecución de compra
        """
        precio_real = precio * (1 + self.slippage)
        coste = precio_real * size

        comision = coste * self.commission

        coste_total = coste + comision

        return precio_real, coste_total


    def ejecutar_venta(self, precio, size):
        """
        Simula ejecución de venta
        """
        precio_real = precio * (1 - self.slippage)

        ingreso = precio_real * size

        comision = ingreso * self.commission

        ingreso_final = ingreso - comision

        return precio_real, ingreso_final