import math
import statistics   
import csv
#acá lo primero que agregamos son las librerias que vamos a usar en todo nuestro código.
mediciones = []
#ponemos la lista mediciones para que no se vea afectadapor el resto del codigo y quede de forma global.
def pedir_positivos(mensaje):
#lo que queremos es que haya un número flotante positivo por eso la llamamos así.
while true:
    try:
        valor = float(input(mensaje))
        if valor <= 0:
            print("Por favor ingrese un número positivo.")
        else:            
            return valor
        except ValueError:
            print("Por favor ingrese un número.")
def calcula_g(L, T):
    #calcula g por medio de la formula g=4π²L/T²
    g = (4 * math.pi ** 2 * L) / (T ** 2)
    return g
def agregar_medición():
    #vamoa a añadir las mediciones añadiendola en una tupla en la lista de mediciones.
    #esta es la primera opción que vamoy a añadir.
    L = pedir_positivos("Ingrese la longitud del péndulo (en metros): ")
    T = pedir_positivos("Ingrese el período del péndulo (en segundos): ")
    mediciones.append((L, T))
    print("Medición añadida con éxito")
def mostrar_tabla():
    #la segunda opción que quiero añadir es para mostrar una tabla con las mediciones añadidas.
    print("Tabla de mediciones:")
    if not mediciones:
        print("No hay mediciones para mostrar.")
        return
    #acá voy a hacer un cuadro con los datos que tenemos en medicionespara hacerlo más visual y entendible.
    #primero coloco 52 guiones para que se vea como un cuadro y luego 
    #los encabezados de cada columna posteriormente coloco 52 guiones para que se vea como un cuadro otra vez.
    print("\n" + "-" * 52)
    print(f"{'N°':<5} | {'L (m)':<12} | {'T (s)':<12} | {'g (m/s^2)':<12}")
    print("-" * 52)
    #acontrinuación creo un bucle con for para agregar cada una de las mediciones numeradas
    #y que se vea de forma ordenada en la tabla. 
    #tambien le agrego g en la abla para ver tanto las aceleraciones de la gravedad como la Longitud y el periodo.
    for i, (L, T) in enumerate(mediciones, start=1):
        g = calcular_g(L, T)
        print(f"{i:<5} | {L:<12.4f} | {T:<12.4f} | {g:<12.4f}")
    print("-" * 52)
    #vamos a hacer la función mostrar menu para saber que opciones elegir  ppnemos esta funión dentro de otra
    #función llamada main para identificar rapidamente donde esta la función principal
    #podría cambiarle el nombre pero es más rapido así.
def main():
    #procedemos a hacer un bucle para que el usuario elija opciones indefinidamente
    #hasta que le de a la opción salir.
    while True:
        mostrar_menu()
        opcion = input("Elige una opcion: ").strip()
#acá elige una opción y dependiendo de la opción que elija se ejecutará una función u otra. 
        if opcion == "1":
            agregar_medicion()
        elif opcion == "2":
            mostrar_tabla()
            #acá una vez definimos las opciones uno y dos y que cada una llame respectivamente
            #a su función y e ejecuta y así con el resto de las opciones.

        elif opcion in ("3", "4", "5", "6", "7"):
            print("Opción en construcción...")
        elif opcion == "8":
            print("Saliendo del laboratorio virtual. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Elige un número del 1 al 8.")

if __name__ == "__main__":
    main()
