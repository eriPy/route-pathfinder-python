# funcion para evaluar el recorrio directo que debe tomar alguien desde una ruta a otra
def evaluar_rutas(rutas: dict[str, dict[str, list[str]]], origen: str, destino: str, mapa: list[str]) -> bool:
    # si el destino de la funcion es el origen quiere decir que ya termino la recursividad
    if destino == origen:
        mapa.append(destino)
        return True
    # se obtienen las claves valor principales de la ruta
    for clave, valor in rutas.items():
        # si el destino es algun valor de las elecciones e regresa dando la clave principal
        if destino == clave:
            mapa.append(destino)
            # ahora el destino sera la clave que tiene esa opcion
            return evaluar_rutas(rutas, origen, clave, mapa)
        # se buscan conseguir las claves valor del diccionario de adentro
        for clave_opcion, valor_opcion in valor.items():
            # si el destino es igual a la clave de la opcion osea que termino el recorrido de la opcion
            if clave_opcion == destino:
                mapa.append(clave_opcion)
                # se regresa ahora buscando la clave de las opciones como destino
                return evaluar_rutas(rutas, origen, clave, mapa)
            # evalua si el destino esta en la lista de valor opcion o no
            if destino in valor_opcion:
                # recorre todos los elementos de la lista hasta llegar al destino
                for i in valor_opcion:
                    if i == destino:
                        mapa.append(i)
                        # se obtiene el valor del anterior de la lista
                        anterior: int = valor_opcion.index(i) - 1
                        # si todavia no ha llegado al inicio recorre de nuevo
                        if anterior >= 0:
                            return evaluar_rutas(rutas, origen, valor_opcion[anterior], mapa)
                        # si ya termino el recorrido y el index es -1 osea ya no hay mas elementos
                        else:
                            # se hace de nuevo pero con el destino como la opcion del viaje
                            return evaluar_rutas(rutas, origen, clave_opcion, mapa)
    # si no continuo devolvera un false
    return False

# cuando una funcion en python no devolvera nada se toma que devolvera un None
def main() -> None:
    rutas_calles: dict[str, dict[str, list[str]]] = {
        "Plaza_Mayor": {
            "Avenida_Reforma": ["Casa_1", "Casa_2", "Mercado_Central"],
            "Calle_Sol": ["Casa_3", "Farmacia_2", "Hospital_Norte"]
        },
        "Mercado_Central": {
            "Calle_Luna": ["Puesto_1", "Puesto_2", "Estadio_Sur"],
            "Avenida_Rio": ["Panaderia_1", "Terminal_Este"]
        },
        "Hospital_Norte": {
            "Calle_Pinos": ["Farmacia_1", "Clinica_2", "Parque_Central"]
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
    recorrido_hecho: list[str] = []
    if evaluar_rutas(rutas_calles, "Plaza_Mayor", "Aeropuerto", recorrido_hecho):
        for n, i in enumerate(reversed(recorrido_hecho), start=1):
            print(f"{n}. {i}")
    else:
        print("No se encontro el destino en el diccinario")

if __name__ == "__main__":
    main()