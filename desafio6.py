produto = [{
    "nome": "Teclado",
    "preço": 120.50,
    "categoria": "Periféricos",
    "estoque": 10
    },
    { 
    "nome": "mouse",
    "preço": 60.50,
    "categoria": "Periféricos",
    "estoque": 100
    },
    {
    "nome": "mouse",
    "preço": 60.50,
    "categoria": "Periféricos",
    "estoque": 100
    }    
]
print("temos: ", produto[0] ["nome"])
print("o mouse custa: ", produto[1] ["preço"])
produto[2] ["estoque"] = 50
print("a lista atualizada de produtos é: ", produto)