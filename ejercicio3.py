# Programa que calcula la transpuesta de una matriz usando lambda

# Se ingresa la matriz como listas de listas
rows = int(input("Número de filas: "))
cols = int(input("Número de columnas: "))

matrix = []
for i in range(rows):
    row = list(map(int, input(f"Ingrese los {cols} elementos de la fila {i+1} separados por comas: ").split(",")))
    matrix.append(row)

# Se calcula la transpuesta con lambda
transpose = list(map(lambda i: list(map(lambda row: row[i], matrix)), range(len(matrix[0]))))

print("\nMatriz transpuesta:")
for row in transpose:
    print(row)
