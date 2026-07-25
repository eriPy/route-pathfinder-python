import  matplotlib.pyplot as mpl

# ahora la funcion va a tener un camino fijo, desde la lista, y el resultado de todos los camninos que puedan llegar a un lado
def encontrar_rutas(
        rutas: dict[str, dict[str, list[str]]], origen: str, destino: str, camino: list[str], caminos: list[list[str]]
) -> None:
    # se separa todo en clave y valor primero
    for clave, valor in rutas.items():
        # luego se evalua cual clave es igual al origen y ignora las que no son iguales
        if clave == origen: # si son iguales quiere decir que es una rama de evaluacion
            camino.append(clave)
            # se evaluan las los valore de cada clave
            for clave_secundaria, valor_secundario in valor.items():
                inicio: int = len(camino) # ya que recorrera cada elemento dentro de las lista es mejor guardalo
                # si el destino se encuentra en este valor quiere decir que tiene la ruta que lo lleva ahi
                if destino in valor_secundario:
                    # se guarda la clave de la ruta con el destino
                    camino.append(clave_secundaria)
                    # se obtiene el index del destino para cortarlo cuando llegue
                    index_final: int = valor_secundario.index(destino)
                    # se guardan los elementos
                    camino.extend(valor_secundario[:index_final + 1])
                    # al terminar se guarda el camino en caminos
                    caminos.append(camino.copy()) # se guarda una copia el resultado correcto
                    del camino[inicio:] # reinicia todo desde el comienzo
                else: # si no se encuentra el destino en esta lista se busca considerando como nuevo origen la siguiente interseccion
                    # se guardan los elementos en el camino, al final si no coincidieron con el destino no los guardara en caminos
                    camino.append(clave_secundaria)
                    camino.extend(valor_secundario[:-1]) # se guardan todos menos el ultimo para evitar duplicados
                    encontrar_rutas(rutas, valor_secundario[-1], destino, camino, caminos)
                    del camino[inicio:] # si no encontro nada al terminar la recursividad va a elimnar la lista

def main() -> None:
    rutas_calles: dict[str, dict[str, list[str]]] = {
        "Plaza_Mayor": {
            "Avenida_Reforma": ["Casa_1", "Casa_2", "Mercado_Central"],
            "Calle_Sol": ["Casa_3", "Farmacia_2", "Hospital_Norte"],
            "Calle_Directa": ["Peaje_1", "Aeropuerto"]
        },
        "Mercado_Central": {
            "Calle_Luna": ["Puesto_1", "Puesto_2", "Estadio_Sur"],
            "Avenida_Rio": ["Panaderia_1", "Terminal_Este"]
        },
        "Hospital_Norte": {
            "Calle_Pinos": ["Farmacia_1", "Clinica_2", "Parque_Central"],
            "Calle_Corta": ["Cruce_Norte", "Terminal_Este"]
        },
        "Estadio_Sur": {
            "Avenida_Deportes": ["Gimnasio_1", "Cancha_2", "Terminal_Este"]
        },
        "Terminal_Este": {
            "Calle_Andenes": ["Anden_1", "Anden_2", "Aeropuerto"]
        },
        "Parque_Central": {
            "Calle_Robles": ["Kiosco_1", "Fuente_2", "Aeropuerto"]
        },
        "Aeropuerto": {}
    }
    rutas_caminos: list[list[str]] = []
    encontrar_rutas(rutas_calles, "Plaza_Mayor", "Aeropuerto", [], rutas_caminos)
    if len(rutas_caminos) > 0: # si tiene al menos 1 lista
        for n, i in enumerate(rutas_caminos, start=1):
            print(f"camino: {n}")
            for x, j in enumerate(i, start=1):
                print(f"{x}. {j}")
    else:
        print("No se encontro el destino en las rutas")
    numero_ruta: list[str] = []
    total_movimientos: list[int] = []
    for n, i in enumerate(rutas_caminos, start=1):
        numero_ruta.append(f"ruta {n}")
        total_movimientos.append(len(i)) # se obtiene el total de movimientos en cada lista
    mpl.bar(numero_ruta, total_movimientos) # (x, y)
    mpl.xlabel("rutas") # el nombre de cada linea
    mpl.ylabel("movimientos")
    mpl.show() # mostrar como es

if __name__ == "__main__":
    main()