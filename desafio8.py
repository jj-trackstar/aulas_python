lista = [
{"nome": "servidor 01", "temperatura": 25, "umidade": 50},
{"nome": "servidor 02", "temperatura": 32, "umidade": 55},
{"nome": "servidor 03", "temperatura": 27, "umidade": 75},
{"nome": "servidor 04", "temperatura": 28, "umidade": 60},
{"nome": "servidor 05", "temperatura": 35, "umidade": 80},
]
for serv in lista:
    if serv["umidade"] > 70:
        print(serv["nome"], "- alerta")
    elif serv["temperatura"] > 30:
        print(serv["nome"], "- alerta")
    else:
        print(serv["nome"], '- normal')