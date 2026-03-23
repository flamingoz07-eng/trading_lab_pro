from core.broker_simulator import BrokerSimulator
from core.report import generar_reporte
from core.risk_manager import RiskManager
print("🚨 ESTOY EN ENGINE PRO 🚨")

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import random
import time
import matplotlib.pyplot as plt
from strategies.moving_average import moving_average_strategy

# =========================
# CONFIGURACIÓN
# =========================
CAPITAL_INICIAL = 1_000_000
PASOS = 100
VELOCIDAD = 0.3   # segundos (más alto = más lento)

# =========================
# INICIALIZACIÓN
# =========================
capital = CAPITAL_INICIAL
risk_manager = RiskManager(capital)
broker = BrokerSimulator()
position = 0 
price = 100

prices = []
capital_curve = []

print("🚀 Trading Lab Engine iniciado (Modo Simulador)")
print(f"💰 Capital inicial: {capital:,.0f}")
print("-" * 50)

# =========================
# SIMACIÓN DE PRECIOS
# =========================
for _ in range(PASOS):
    price += random.uniform(-1, 1)
    prices.append(price)

signals = moving_average_strategy(prices)


# =========================
# SIMULACIÓN DE TRADING
# =========================
for i in range(PASOS):

    current_price = prices[i]
    signal = signals[i]
# media móvil de tendencia
if i >= 50:
    ma_trend = sum(prices[i-50:i]) / 50
else:
    ma_trend = current_price

    estado = "💵 EFECTIVO" if position == 0 else "📈 COMPRADO"

if  signal == "BUY" and position == 0 and current_price > ma_trend:

    stop_loss = current_price * 0.02

    size = risk_manager.calcular_tamano_posicion(stop_loss)

    precio_real, coste = broker.ejecutar_compra(current_price, size)

    if coste <= capital:
       position = size
       capital -= coste
       stop_price = precio_real - stop_loss
       take_profit = precio_real + (stop_loss * 2)
    
    
    print (f"🟢 BUY {size:.0f} @ {precio_real:6.2f} | STOP {stop_price:6.2f}")
    
else:
    print("⚠️ Capital insuficiente para abrir posición")

size = risk_manager.calcular_tamano_posicion(stop_loss)


if coste <= capital:

    position = size
    capital -= coste

    
    stop_price = precio_real - stop_loss

    risk_manager.actualizar_capital(capital)

    print(f"🟢 BUY {size:.0f} @ {precio_real:6.2f} | STOP {stop_price:6.2f}")

else:
       print("⚠️ Capital insuficiente para abrir posición")
       stop_loss = 2
       size = risk_manager.calcular_tamano_posicion(stop_loss)

       precio_real, coste = broker.ejecutar_compra(current_price, size)

if  coste <= capital:

        position = size
        capital -= coste

        print(f"🟢 BUY {size:.0f} @ {current_price:6.2f}")
        risk_manager.actualizar_capital(capital)
else:
            print("⚠️ Capital insuficiente para abrir posición")
if  signal == "BUY" and position == 0:

    stop_loss = 2
    size = risk_manager.calcular_tamano_posicion(stop_loss)

    precio_real, coste = broker.ejecutar_compra(current_price, size)

    if coste <= capital:

        position = size
        capital -= coste

        stop_price = precio_real - stop_loss

        risk_manager.actualizar_capital(capital)

        print(f"🟢 BUY {size:.0f} @ {precio_real:6.2f} | STOP {stop_price:6.2f}")

else:
        print("⚠️ Capital insuficiente para abrir posición")


# 🔴 AQUÍ agregamos el STOP LOSS
if    position > 0 and current_price <= stop_price:

    precio_real, ingreso = broker.ejecutar_venta(current_price, position)

    capital = ingreso
    position = 0

    risk_manager.actualizar_capital(capital)

    print(f"🛑 STOP LOSS @ {precio_real:6.2f}")


elif signal == "SELL" and position > 0:

    precio_real, ingreso = broker.ejecutar_venta(current_price, position)

    capital = ingreso
    position = 0

    risk_manager.actualizar_capital(capital)

    print(f"🔴 SELL @ {precio_real:6.2f}")

elif signal == "SELL" and position > 0:  

    ingreso = position * current_price
    capital = ingreso
    position = 0
    print(f"🔴 SELL @ {current_price:6.2f}")
 
    precio_real, ingreso = broker.ejecutar_venta(current_price, position)
    capital = ingreso
    position = 0

    print(f"🔴 SELL @ {current_price:6.2f}")
    risk_manager.actualizar_capital(capital)
    equity = capital if position == 0 else position * current_price
    capital_curve.append(equity)

    print(
        f"Paso {i:03d} | Precio: {current_price:6.2f} | "
        f"Capital: {equity:,.0f} | Estado: {estado}"
    )

    time.sleep(VELOCIDAD)

# =========================
# CIERRE
# =========================
if  position > 0:
    capital = position * prices[-1]

    print("-" * 50)
    print(f"💰 Capital final: {capital:,.2f}")

    generar_reporte(CAPITAL_INICIAL, capital, capital_curve)

# =========================
# GRÁFICO
# =========================
plt.plot(capital_curve)
plt.title("Curva de Capital – Trading Lab")
plt.xlabel("Tiempo")
plt.ylabel("Capital ($)")
plt.show()

# update proyecto completo
# conexión final ok