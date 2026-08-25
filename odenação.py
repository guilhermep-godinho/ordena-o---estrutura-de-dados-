from datetime import datetime

inicio = datetime.now()

with open("listaOdenada.txt", "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()

ordenada = sorted(set(conteudo))

fim = datetime.now()

tempo = (fim - inicio).total_seconds() * 1000

print("TEMPO:", tempo, "ms")