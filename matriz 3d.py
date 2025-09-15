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


def promedio_ciudades(temperaturas, nombres_ciudades):
    """
    Calcula el promedio de temperatura de cada ciudad.

    temperaturas: lista 3D con formato [ciudad][semana][día]
    nombres_ciudades: lista con los nombres de las ciudades
    """
    promedios = {}

    for i, ciudad in enumerate(temperaturas):
        suma = 0
        contador = 0
        for semana in ciudad:
            for dia in semana:
                suma += dia
                contador += 1
        promedio = suma / contador if contador > 0 else 0
        promedios[nombres_ciudades[i]] = promedio

    return promedios


# Ejemplo con 3 ciudades, 4 semanas y 7 días cada una
temperaturas = [
    [  # Ciudad 1
        [30, 32, 29, 31, 28, 27, 33],  # Semana 1
        [29, 30, 28, 27, 26, 25, 29],  # Semana 2
        [31, 30, 32, 33, 29, 28, 30],  # Semana 3
        [28, 27, 26, 25, 29, 30, 31]  # Semana 4
    ],
    [  # Ciudad 2
        [22, 23, 21, 20, 19, 22, 24],
        [21, 20, 22, 23, 22, 21, 20],
        [19, 18, 20, 21, 19, 20, 22],
        [23, 22, 21, 20, 24, 25, 23]
    ],
    [  # Ciudad 3
        [15, 16, 14, 15, 17, 16, 15],
        [14, 13, 15, 16, 15, 14, 15],
        [17, 18, 16, 15, 17, 18, 16],
        [15, 14, 15, 16, 15, 14, 15]
    ]
]

nombres = ["Ciudad A", "Ciudad B", "Ciudad C"]

resultado = promedio_ciudades(temperaturas, nombres)

print("Promedio de temperaturas por ciudad:")
for ciudad, prom in resultado.items():
    print(f"{ciudad}: {prom:.2f} °C")
