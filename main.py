
pacientes = [ 
    {"nombre": "Nancy","edad": 48, "cancer": True},
    {"nombre": "Ana", "edad": 62, "cancer": True},
    {"nombre": "Gustavo", "edad": 16, "cancer": False}
]

for paciente in pacientes:
    if paciente["cancer"]:
        if paciente["edad"] > 50:
            print(paciente["nombre"], "alto riesgo")
        else: 
            print(paciente["nombre"], "riesgo moderado")
    else:
        print(paciente["nombre"], "paciente sin cancer")