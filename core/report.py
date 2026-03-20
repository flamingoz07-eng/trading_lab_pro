from core.metrics import calcular_retorno, max_drawdown


def generar_reporte(capital_inicial, capital_final, curva_capital):

    retorno = calcular_retorno(capital_inicial, capital_final)
    drawdown = max_drawdown(curva_capital)

    print("\n📊 RESULTADOS DEL BACKTEST")
    print("-" * 40)

    print(f"Capital inicial : {capital_inicial:,.2f}")
    print(f"Capital final   : {capital_final:,.2f}")
    print(f"Retorno total   : {retorno:.2f}%")
    print(f"Max Drawdown    : {drawdown:.2f}%")