lista = [
    {"nome": "Equipamento 01", "temperatura": 25},
    {"nome": "Equipamento 02", "temperatura": 32},
    {"nome": "Equipamento 03", "temperatura": 28},
    {"nome": "Equipamento 04", "temperatura": 35},
    {"nome": "Equipamento 05", "temperatura": 38},
    {"nome": "Equipamento 06", "temperatura": 42},
    {"nome": "Equipamento 07", "temperatura": 27},

    ]
for equipamento in lista:
    if equipamento["temperatura"] > 30:
        print(equipamento["nome"], 'Alerta')
    else:
        print(equipamento["nome"], 'Normal')



