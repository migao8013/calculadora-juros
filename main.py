def calcular_juros(capital, taxa, meses, composto=False):
    if composto:
        montante = capital * ((1 + taxa / 100) ** meses)
    else:
        montante = capital + (capital * (taxa / 100) * meses)
    return {"montante": round(montante, 2), "juros": round(montante - capital, 2)}

cap = float(input("Capital inicial (R$): "))
tx = float(input("Taxa mensal (%): "))
tempo = int(input("Tempo (meses): "))

res = calcular_juros(cap, tx, tempo, composto=True)
print(f"Montante final: R$ {res['montante']} | Total em juros: R$ {res['juros']}")