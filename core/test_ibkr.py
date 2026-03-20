from    core.ibkr_connector import IBKRConnector # type: ignore
from core.order_manager import OrderManager

ib = IBKRConnector()
ib.connect()

order_manager = OrderManager(ib)
order_manager.send_order("BUY", 1, "AAPL")

ib.disconnect()