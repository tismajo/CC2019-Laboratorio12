# Programa que elimina elementos indicados de una lista usando lambda

# Se ingresa la lista inicial
mainList = input("Ingresa los elementos de la lista separados por comas: ").split(",")

# Se ingresa la lista de elementos a eliminar
deleteList = input("Ingresa los elementos a eliminar separados por comas: ").split(",")

# Se filtran los elementos no presentes en la lista de eliminación
remainingList = list(filter(lambda x: x not in deleteList, mainList))

print("\nLista resultante:")
print(remainingList)
