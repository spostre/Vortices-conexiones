node = input("Ingrese un nodo siguiendo la estructura del formato: A:BC;D:C;E:DF: ")
grupos = node.split(';')

for grupo in grupos:
    if ':' in grupo:
        origen, destinos = grupo.split(':')
        print(f"El nodo {origen} apunta a: {destinos}")

        cantidad = len(destinos)
        print(f'{origen} = {cantidad}')
