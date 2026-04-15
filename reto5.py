import random
import time

canciones = []

while True:
    print("\n Bienvenido")
    print("*" * 10, "GESTOR DE MÚSICA", "*" * 10)
    print("\n===========================")
    print("1. Agregar cancion")
    print("2. Visualizar biblioteca")
    print("3. Ordenar A-Z")
    print("4. Borrar cancion")
    print("5. Mezclar lista (Random)")
    print("6. Salir")
    print("===========================")

    try:
        opcion = int(input("Seleccione una opcion: "))
    except ValueError:
        print("Error: Ingrese un numero valido.")
        time.sleep(2)
        continue

    if opcion == 1:
        nueva = input("Nombre de la cancion: ")
        if nueva.strip():
            canciones.append(nueva)
            print("Se agrego a tu playlist")
        else:
            print("Error, nombre invalido")

    elif opcion == 2:
        if canciones:
            print("\nCanciones en biblioteca:")
            for c in canciones:
                print("_", c)
        else:
            print("La biblioteca esta vacia.")

    elif opcion == 3:
        canciones.sort()
        print("Lista ordenada")

    elif opcion == 4:
        borrar = input("¿Que cancion deseas borrar?: ")
        if borrar in canciones:
            canciones.remove(borrar)
            print("Eliminada correctamente")
        else:
            print("La cancion no existe.")

    elif opcion == 5:
        random.shuffle(canciones)
        print("Lista mezclada!")

    elif opcion == 6:
        print("Bye. Escuchanos pronto....!")
        break   # ← Ahora sí está dentro del while

    else:
        print("Opcion invalida, vuelva a intentarlo")
