from Algoritmo_de_rutas.practicas.recorrido_simple import recorrido

mapa: dict[str, list[str]] = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": ["G"],
    "E": ["G"],
    "F": ["G"],
    "G": ["H"],
    "H": []
}
recorrido: list = []
def evaluar_ruta(mapa_rutas: dict[str, list[str]], origen: str, destino: str, hoja_ruta: list) -> bool:
    # si el dstino es igual al origen osea si ya se llego a donde se esta:
    if destino == origen:
        return True
    # primero se recorre por clave valor del mapa
    for clave, valor in mapa_rutas.items():
        # luego se recorre cada elemento de la lista de los valores
        for i in valor:
            # si el elemento de la lista es igual al destino lo guarda en la hoja de rutas
            if i == destino:
                hoja_ruta.append(clave)
                # vuelve a iniciar hasta que i sea igual al origen
                return evaluar_ruta(mapa_rutas, origen, clave, hoja_ruta)
    # si no encontro nada dara false
    return False
if evaluar_ruta(mapa, "B", "H", recorrido):
    for posicion, i in enumerate(reversed(recorrido), start=1):
        print(f"{posicion}. {i}")
else:
    print("Hubo un problema buscando una ruta")

rutas_bus: dict[str, list[str]] = {
    "Terminal_Central": ["Ruta_101", "Ruta_102"],
    "Ruta_101": ["Parada_Norte", "Parada_Sur"],
    "Ruta_102": ["Parada_Este"],
    "Parada_Norte": ["Cruce_5"],
    "Parada_Sur": ["Cruce_5", "Cruce_8"],
    "Parada_Este": ["Cruce_8"],
    "Cruce_5": ["Zona_Industrial"],
    "Cruce_8": ["Zona_Industrial", "Zona_Comercial"],
    "Zona_Industrial": ["Destino_Final"],
    "Zona_Comercial": ["Destino_Final"],
    "Destino_Final": []
}
recorrido_hecho: list = []
def evaluar_ruta_recorrido(mapa_rutas: dict[str, list[str]], origen: str, destino: str, hoja_ruta: list) -> bool:
    if destino == origen:
        hoja_ruta.append(destino)
        return True
    for clave, valor in mapa_rutas.items():
        # se evalua si en la lista esta el destino
        if destino in valor:
            # por cada elemento en la lista se recorrera hasta llegar al destino
            for i in valor:
                hoja_ruta.append(i)
                # si el elemento es igual al destino se guarda la clave y se termina el bucle
                if i == destino:
                    return evaluar_ruta_recorrido(mapa_rutas,origen, clave, hoja_ruta)
    return False
if evaluar_ruta_recorrido(rutas_bus, "Terminal_Central", "Destino_Final", recorrido_hecho):
    for posicion, i in enumerate(reversed(recorrido_hecho), start=1):
        print(f"{posicion}. {i}")
else:
    print("Hubo un problema buscando una ruta")