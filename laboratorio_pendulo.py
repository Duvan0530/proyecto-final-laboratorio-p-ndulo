import math
import statistics   
import csv
#acá lo primero que agregamos son las librerias que vamos a usar en todo nuestro código.
mediciones = []
#ponemos la lista mediciones para que no se vea afectadapor el resto del codigo y quede de forma global.
def pedir_positivos(mensaje):
#lo que queremos es que haya un número flotante positivo por eso la llamamos así.
 while True:
   try:
        valor = float(input(mensaje))
        if valor <= 0:
            print("Por favor ingrese un número positivo.")
        else:            
            return valor
   except ValueError:
        print("Por favor ingrese un número.")
def calcular_g(L, T):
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
def mostrar_menu():
    # vamos a hacer la función mostrar menu para saber que opciones elegir
    print("\n===== LABORATORIO VIRTUAL DEL PENDULO =====")
    print("1. Agregar medicion")
    print("2. Mostrar tabla de datos")
    print("3. Calcular g promedio e incertidumbre")
    print("4. Ajuste lineal T^2 vs L")
    print("5. Detectar posibles outliers")
    print("6. Guardar datos en CSV")
    print("7. Cargar datos desde CSV")
    print("8. Salir")
    #procedemos a hacer la función obtener lista g para que nos devuelva una lista con los valores de g calculados a partir de las mediciones.
    #para despues usarla en calcular promedio para calcular la media, desviación estándar e incertidumbre estándar.
def obtener_lista_g():
    # Función auxiliar: recorre cada tupla (L, T) de mediciones y arma una lista solo con los valores de g.
    return [calcular_g(L, T) for L, T in mediciones]

def calcular_g_promedio():
    # Opción 3: Calcula media, desviación estándar muestral e incertidumbre estándar.
    if len(mediciones) < 2:
        print("Error: Se requieren al menos 2 mediciones para este cálculo.")
        return

    valores_g = obtener_lista_g()
    n = len(valores_g)
    media = statistics.mean(valores_g)
    desviacion = statistics.stdev(valores_g)
    incertidumbre = desviacion / math.sqrt(n)
    print(f"\nNumero de mediciones: {n}")
    print(f"g promedio: {media:.4f} m/s^2")
    print(f"Desviacion estandar: {desviacion:.4f} m/s^2")
    print(f"Incertidumbre estandar: {incertidumbre:.4f} m/s^2")
    print(f"Resultado: g = {media:.4f} +/- {incertidumbre:.4f} m/s^2")
#acá mostramos todo lo que se hace ósea mostramos la media la incenrtidumbre
#y la desviación estándar de los valores de g calculados a partir de las mediciones.
def detectar_outliers():
    # Opción 5: Detecta mediciones atípicas cuyo valor absoluto de puntuación z sea mayor a 2.
    if len(mediciones) < 3:
        print("Error: Se requieren al menos 3 mediciones para detectar outliers.")
        return

    valores_g = obtener_lista_g()
    media = statistics.mean(valores_g)
    desviacion = statistics.stdev(valores_g)

    if desviacion == 0:
        print("Todas las mediciones dan el mismo valor de g; no hay outliers.")
        return
    outliers = []
    #creamos un bucle for para recorrer cada medición y calcular la puntuación z de cada valor de g.
    for i, ((L, T), g) in enumerate(zip(mediciones, valores_g), start=1):
            z = (g - media) / desviacion
            if abs(z) > 2:
                outliers.append((i, L, T, g, z))
    #si no se muestran outliers se mostrará un mensaje indicando que no se detectaron posibles 
    #outliers, de lo contrario se mostrará una lista de las mediciones que son posibles outliers
    #junto con sus valores de L, T, g y z.
    if not outliers:
            print("No se detectaron posibles outliers (ninguna medición tiene |z| > 2).")
    else:
            print("\nPosibles outliers detectados (|z| > 2):")
            for num, L, T, g, z in outliers:
                print(f"Medicion {num}: L={L:.4f} m, T={T:.4f} s, g={g:.4f} m/s^2, z={z:.4f}")
def ajuste_lineal():
    # Opción 4: Realiza regresión lineal por mínimos cuadrados de T^2 vs L.
    if len(mediciones) < 2:
        print("Error: Se requieren al menos 2 mediciones para el ajuste lineal.")
        return

    n = len(mediciones)
    x = [L for L, _ in mediciones]       # Lista con las longitudes L
    y = [T ** 2 for _, T in mediciones]  # Lista con los periodos al cuadrado T^2

    sum_x = sum(x)
    sum_y = sum(y)
    sum_xy = sum(xi * yi for xi, yi in zip(x, y))
    sum_x2 = sum(xi ** 2 for xi in x)

    denominador = n * sum_x2 - (sum_x ** 2)

    # Validar que no todas las longitudes L sean iguales (evita división por cero)
    if abs(denominador) < 1e-12:
        print("Error: No se puede realizar el ajuste (todas las longitudes L son iguales).")
        return

    m = (n * sum_xy - sum_x * sum_y) / denominador
    b = (sum_y - m * sum_x) / n

    print(f"\nEcuacion ajustada: T^2 = {m:.4f} * L + ({b:.4f})")

    # Validar que la pendiente no sea prácticamente cero antes de dividir para hallar g
    if abs(m) < 1e-12:
        print("La pendiente es practicamente cero; no se puede estimar g.")
    else:
        g_ajuste = (4 * (math.pi ** 2)) / m
        print(f"Gravedad estimada por ajuste (g_ajuste): {g_ajuste:.4f} m/s^2")
ARCHIVO_CSV = "datos_pendulo.csv"

def guardar_csv():
    # Opción 6: Guarda las mediciones (L, T) en datos_pendulo.csv.
    if not mediciones:
        print("Error: No hay mediciones para guardar.")
        return
    try:
        with open(ARCHIVO_CSV, mode="w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(["L", "T"])
            for L, T in mediciones:
                escritor.writerow([L, T])
        print(f"Datos guardados correctamente en '{ARCHIVO_CSV}'.")
    except OSError as e:
        print(f"Error al guardar el archivo '{ARCHIVO_CSV}': {e}")

def cargar_csv():
    # Opción 7: Carga mediciones (L, T) desde datos_pendulo.csv validando los valores.
    global mediciones
    try:
        with open(ARCHIVO_CSV, mode="r", newline="", encoding="utf-8") as archivo:
            lector = csv.reader(archivo)
            nuevas_mediciones = []
            filas_omitidas = 0

            for fila in lector:
                # Saltar filas vacías o el encabezado si existe
                if not fila:
                    continue
                if len(fila) == 2 and fila[0].strip().lower() == "l" and fila[1].strip().lower() == "t":
                    continue

                if len(fila) != 2:
                    filas_omitidas += 1
                    continue

                try:
                    L = float(fila[0].strip())
                    T = float(fila[1].strip())
                    if math.isfinite(L) and math.isfinite(T) and L > 0 and T > 0:
                        nuevas_mediciones.append((L, T))
                    else:
                        filas_omitidas += 1
                except ValueError:
                    filas_omitidas += 1

        if not nuevas_mediciones:
            print(f"Error: No se encontraron mediciones válidas en '{ARCHIVO_CSV}'.")
            return

        mediciones = nuevas_mediciones
        print(f"Se cargaron {len(mediciones)} mediciones desde '{ARCHIVO_CSV}'.")
        if filas_omitidas > 0:
            print(f"Aviso: Se omitieron {filas_omitidas} fila(s) no válida(s).")

    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{ARCHIVO_CSV}'.")
    except OSError as e:
        print(f"Error al leer el archivo '{ARCHIVO_CSV}': {e}")

        mediciones = nuevas_mediciones
        print(f"Se cargaron {len(mediciones)} mediciones desde '{ARCHIVO_CSV}'.")
        if filas_omitidas > 0:
            print(f"Aviso: Se omitieron {filas_omitidas} fila(s) no válida(s).")

    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{ARCHIVO_CSV}'.")
    except OSError as e:
        print(f"Error al leer el archivo '{ARCHIVO_CSV}': {e}")
    
def main():
    #procedemos a hacer un bucle para que el usuario elija opciones indefinidamente
    #hasta que le de a la opción salir.
    while True:
        mostrar_menu()
        opcion = input("Elige una opcion: ").strip()
#acá elige una opción y dependiendo de la opción que elija se ejecutará una función u otra. 
        if opcion == "1":
            agregar_medición()
        elif opcion == "2":
            mostrar_tabla()
            #acá una vez definimos las opciones uno y dos y que cada una llame respectivamente
            #a su función y e ejecuta y así con el resto de las opciones.
        elif opcion == "3":
            calcular_g_promedio()
        elif opcion == "4":
            ajuste_lineal()
        elif opcion == "5":
            detectar_outliers()
        elif opcion == "6":
            guardar_csv()
        elif opcion == "7":
            cargar_csv()
        elif opcion == "8":
            print("Saliendo del laboratorio virtual. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Elige un número del 1 al 8.")

if __name__ == "__main__":
    main()

