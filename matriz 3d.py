# Datos
ciudades = ["Quito", "Guayaquil", "Cuenca"]
dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
semanas = 2  # número de semanas

# Matriz 3D fija: [ciudad][semana][dia]
# Quito -> semana1 y semana2
# Guayaquil -> semana1 y semana2
# Cuenca -> semana1 y semana2
matriz = [
    [  # Quito
        [15, 18, 20, 25, 19, 16, 22],  # Semana 1
        [17, 21, 19, 24, 20, 18, 23]   # Semana 2
    ],
    [  # Guayaquil
        [27, 29, 28, 26, 30, 25, 27],  # Semana 1
        [28, 30, 29, 27, 28, 26, 29]   # Semana 2
    ],
    [  # Cuenca
        [12, 14, 13, 16, 15, 14, 13],  # Semana 1
        [13, 15, 14, 17, 16, 15, 14]   # Semana 2
    ]
]

# Mostrar la matriz completa
print("Matriz de temperaturas (ciudad, semana, día):")
for c in range(len(ciudades)):
    for s in range(semanas):
        print(f"{ciudades[c]} - Semana {s+1}: {matriz[c][s]}")

print("\nPromedios de temperatura por ciudad y semana:")
# Calcular promedios por ciudad y semana
for c in range(len(ciudades)):
    for s in range(semanas):
        suma = 0
        for d in range(len(dias)):
            suma += matriz[c][s][d]
        promedio = suma / len(dias)
        print(f"{ciudades[c]} - Semana {s+1}: {promedio:.2f} °C")
