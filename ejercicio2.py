# Programa que calcula la potencia n-ésima de cada elemento en una lista de enteros usando lambda

# Se ingresa la lista de enteros
numList = list(map(int, input("Ingresa los números separados por comas: ").split(",")))

# Se pide el exponente n
power = int(input("Ingresa el valor de n (potencia): "))

# Se aplica la función lambda para elevar cada elemento
poweredList = list(map(lambda x: x ** power, numList))

print("\nLista resultante con las potencias:")
print(poweredList)
