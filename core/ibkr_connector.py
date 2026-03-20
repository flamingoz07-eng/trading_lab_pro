from config.settings import MODE, IBKR_HOST, IBKR_PORT_PAPER, IBKR_PORT_LIVE, IBKR_CLIENT_ID


class IBKRConnector:

    def __init__(self):
        self.connected = False
        self.mode = MODE  # Guardamos el modo activo

    def connect(self):

        print(f"Modo actual: {self.mode}")

        if self.mode == "SIM":
            print("🔹 Conexión simulada activa.")
            self.connected = True
            return

        if self.mode == "PAPER":
            port = IBKR_PORT_PAPER
        elif self.mode == "LIVE":
            port = IBKR_PORT_LIVE
        else:
            raise ValueError("Modo inválido en configuración.")

        print(f"Conectando a IBKR en {IBKR_HOST}:{port} ...")

        # Aquí irá la conexión real más adelante
        self.connected = True
        print("Conexión IBKR establecida.")

    def place_order(self, action, quantity, symbol):

        if not self.connected:
            print("No estás conectado.")
            return

        if self.mode == "SIM":
            print(f"[SIM] Orden simulada: {action} {quantity} {symbol}")
            return

        if self.mode == "LIVE":
            confirm = input("⚠️ Estás en LIVE. Escribe 'CONFIRMAR' para enviar la orden real: ")
            if confirm != "CONFIRMAR":
                print("Orden cancelada por seguridad.")
                return

        print(f"Orden enviada a IBKR: {action} {quantity} {symbol}")

    def disconnect(self):
        self.connected = False
        print("Desconectado.")