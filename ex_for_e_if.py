sensores = [
    {"nome" : "sensor 01", "temperatura": 25}, 
    {"nome" : "sensor 02", "temperatura": 31},
    {"nome" : "sensor 03", "temperatura": 24},
    {"nome" : "sensor 04", "temperatura": 35}       
]
for sensor in sensores:
    if sensor["temperatura"] > 30:
        print('ALERTA')
    else:
        print('OK')