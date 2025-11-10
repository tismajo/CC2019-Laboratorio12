# Programa que ordena una lista de diccionarios según una key indicada usando lambda

# Se pide al usuario ingresar los diccionarios en formato clave:valor separados por comas
numDicts = int(input("¿Cuántos diccionarios deseas ingresar?: "))
dictList = []

for i in range(numDicts):
    print(f"\nDiccionario {i+1}:")
    items = input("Ingresa los pares clave:valor separados por comas (ej. marca:Ford, modelo:Mustang, año:1964): ")
    d = dict(item.split(":") for item in items.split(","))
    dictList.append(d)

# Se pide la key por la cual se ordenará la lista
sortKey = input("\nIngresa la key por la cual deseas ordenar: ")

# Ordenar usando lambda
sortedList = sorted(dictList, key=lambda x: x.get(sortKey, ""))

print("\nLista ordenada:")
print(sortedList)
