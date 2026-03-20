def calcular_retorno(capital_inicial, capital_final):
    return (capital_final - capital_inicial) / capital_inicial * 100


def max_drawdown(curva_capital):
    peak = curva_capital[0]
    max_dd = 0

    for value in curva_capital:
        if value > peak:
            peak = value

        dd = (peak - value) / peak

        if dd > max_dd:
            max_dd = dd

    return max_dd * 100