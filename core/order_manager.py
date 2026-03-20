class OrderManager:

    def __init__(self, connector):
        self.connector = connector

    def send_order(self, action, quantity, symbol):

        if not self.connector.connected:
            print("OrderManager: No hay conexión activa.")
            return

        print("OrderManager: Procesando orden...")
        self.connector.place_order(action, quantity, symbol)