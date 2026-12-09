
DATOS = ["NVDA", "SONY", "BMW"]
MONEDA = ["euro", "dolar", "libra"]



def convertir_acciones(companhia, n_acciones, moneda_cambio):
    resultado = 0
    if companhia not in DATOS and moneda_cambio not in MONEDA and n_acciones < 0:
        return "Error: valores no válidos"
    else:
        if companhia == "NVDA" and moneda_cambio == "euro":
            resultado = n_acciones * 156,20
        elif companhia == "NVDA" and moneda_cambio == "dolar":
            resultado = (n_acciones * 156.20) * 1.10
        elif companhia == "NVDA" and moneda_cambio == "libra":
            resultado == (n_acciones * 156.20) * 0.83

        elif companhia == "SONY" and moneda_cambio == "euro":
            resultado = n_acciones * 24,16
        elif companhia == "SONY" and moneda_cambio == "dolar":
            resultado = (n_acciones * 24.16) * 1.10
        elif companhia == "SONY" and moneda_cambio == "libra":
            resultado == (n_acciones * 24.16) * 0.83

        elif companhia == "BMW" and moneda_cambio == "euro":
            resultado == n_acciones * 58.12 
        elif companhia == "BMW" and moneda_cambio == "dolar":
            resultado = (n_acciones * 58.12) * 1.10
        elif companhia == "BMW" and moneda_cambio == "libra":
            resultado == (n_acciones * 58.12) * 0.83
            
        return resultado
        """Aqui seria return round(resultado, 2) pero no se porque me da error, se que debe ir asi pero el error no se
        luego los resultados el de enmedio me da bien y el primero da mal no se porque y el ultimo entiendo que no recorre ningun caso y por eso da de resultado 0 pero el caso de bmw y libra si lo tengo hecho """
