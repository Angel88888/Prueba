import matplotlib.pyplot as plt
import numpy as np
import os
 """
    Lee un archivo de registro sísmico (formato: N, dt, luego N pares NS EO)
    y genera una gráfica con dos subplots. La guarda como PNG en la misma
    carpeta del archivo de entrada.
    """
def GraficarRegistro(arch, mostrar=False):
    """
    Lee un archivo de registro sísmico (formato: N, dt, luego N pares NS EO)
    y genera una gráfica con dos subplots. La guarda como PNG en la misma
    carpeta del archivo de entrada.
    """
    try:
        with open(arch, "r") as file:
            N = int(file.readline())
            dt = float(file.readline())
            NS = np.zeros(N, dtype=float)
            EO = np.zeros(N, dtype=float)
            for i in range(N):
                data = file.readline().split()
                NS[i] = float(data[0])
                EO[i] = float(data[1])
    except Exception as e:
        print(f"Error al leer el archivo {arch}: {e}")
        return

    t = np.linspace(0.0, dt * (N - 1), N, endpoint=True)

    plt.figure(figsize=(8, 6))
    plt.subplot(2, 1, 1)
    plt.plot(t, NS)
    plt.title("NS")
    plt.ylabel("Acel")
    plt.grid()
    plt.subplot(2, 1, 2)
    plt.plot(t, EO)
    plt.title("EO")
    plt.xlabel("Tiempo (s)")
    plt.ylabel("Acel")
    plt.grid()
    plt.tight_layout()

    # Guardar la imagen en la misma carpeta que el archivo .r
    directorio = os.path.dirname(arch)
    nombre_base = os.path.splitext(os.path.basename(arch))[0]
    salida = os.path.join(directorio, nombre_base + ".png")
    plt.savefig(salida)
    if mostrar:
        plt.show()
    plt.close()
    print(f"Gráfica guardada: {salida}")

def ContadorDeLetras(arch, verbose=False):
    """
    Lee un archivo de texto que contiene rutas o nombres (una por línea)
    y aplica una transformación específica (inversión desde la posición 6
    hacia atrás, búsqueda de '_', etc.) para generar un nombre de archivo
    con extensión .r.
    Retorna una lista con las rutas generadas.
    Si verbose=True, imprime el detalle del proceso.
    """
    if not os.path.isfile(arch):
        print(f"Error: El archivo '{arch}' no existe.")
        return []

    rutas_generadas = []
    try:
        with open(arch, "r", encoding="utf-8") as f:
            for num_linea, linea in enumerate(f, start=1):
                linea = linea.rstrip("\n")
                longitud = len(linea)

                if longitud == 0:
                    if verbose:
                        print(f"Línea {num_linea}: (vacía)")
                    continue

                if verbose:
                    print(f"\n--- Línea {num_linea} ---")
                    for i, char in enumerate(reversed(linea), start=1):
                        print(f"{i}: {char}")

                # Cambio: ahora desde posición 6 (en lugar de 2)
                if longitud >= 6:
                    # Invertir desde la sexta posición desde atrás (índice -6)
                    subcadena_inversa = linea[-6::-1]  # desde pos 6 hasta inicio, invertido
                    pos_guion = subcadena_inversa.find("_")
                    if pos_guion != -1:
                        extraido = subcadena_inversa[:pos_guion]
                    else:
                        extraido = subcadena_inversa
                    # Volver a invertir para restaurar orden original
                    extraido = extraido[::-1]
                    # Concatenar con texto anterior (toda la línea)
                    texto_anterior = linea[:longitud]  # equivalente a linea[:longitud-0]
                    combinado = texto_anterior + extraido + ".r"
                    if verbose:
                        print(combinado)
                    rutas_generadas.append(combinado)
                else:
                    if verbose:
                        print("Línea demasiado corta (menos de 6 caracteres) para procesar")
    except Exception as e:
        print(f"Error al procesar el archivo: {e}")
        return []
    return rutas_generadas

# ===== PROGRAMA PRINCIPAL =====
arch_registro = "registro.txt"  # Archivo que contiene las líneas a transformar

# Obtener la lista de archivos .r generados (verbose=True para ver el proceso)
rutas = ContadorDeLetras(arch_registro, verbose=True)

# Procesar cada archivo .r y generar su gráfica
for ruta in rutas:
    print(f"\nProcesando: {ruta}")
    GraficarRegistro(ruta, mostrar=False)  # Cambiar a True si quieres ver cada gráfica