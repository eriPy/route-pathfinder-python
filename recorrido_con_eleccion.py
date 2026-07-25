# ahora cada ruta puede tener una calle distinta con un recorrido secuencial distinto
rutas_calles: dict[str, dict[str, list[str]]] = {
    "Calle_Mayor": {
        "hacia_Plaza": ["Casa_1", "Casa_2", "Casa_3", "Plaza_Central"],
        "hacia_Mercado": ["Casa_1", "Casa_2", "Mercado_Viejo"]
    },
    "Plaza_Central": {
        "hacia_Parque": ["Plaza_Central", "Kiosco", "Parque_Norte"],
        "hacia_Estadio": ["Plaza_Central", "Avenida_5", "Estadio_Municipal"]
    },
    "Mercado_Viejo": {
        "hacia_Terminal": ["Mercado_Viejo", "Calle_8", "Terminal_Sur"]
    },
    "Parque_Norte": {
        "hacia_Salida": ["Parque_Norte", "Puente_Rio", "Salida_Norte"]
    }
}

# funcion para evaluar el origen desde un destino
def encontrar_ruta(rutas: dict[str, dict[str, list[str]]], destino: str) -> str | None:
    # se obtiene la clave on el diccionario
    for clave, valor in rutas.items():
        # se evalua cada clave valor dentro del diccionario para obtener las listas
        for x, y in valor.items():
            # se evalua si en la lista esta el destino
            if destino in y:
                # se devuelve la clave que coincida para obtener la ruta que lleva al destino
                return clave
    return None # si no encontro nada devolvera un None
posicion_inicial = encontrar_ruta(rutas_calles, "Parque_Norte")
if not posicion_inicial:
    print("No se encontro el destino con el mapa brindado")
    exit() # para dejar de seguir la ejecucion
print(f"usted esta en: {posicion_inicial}")

recorrido: list = []
# funcion para evaluar las rutas desde un origen
def evaluar_ruta(rutas: dict[str,dict[str, list[str]]], origen: str, destino: str, mapa: list) -> bool:
    # si el origen es igual al destino, osea cuando la clave sea el destino va a terminar el bucle
    if origen == destino:
        mapa.append(destino)
        return True
    # primero se evalua si el origen esta en la ruta para evaluar si puede llegar a un lugar
    if origen in rutas:
        # se obtienes las claves con sus valores
        for clave, valor in rutas.items():
            # se obtienen las claves con las listas de los diccionarios
            for x, y in valor.items():
                # si el destino esta en la lista del recorrido
                if destino in y:
                    # se guardara el destino primer, luego continuara con el for anterior hasta llenar la lista
                    for i in y:
                        # si el valor coincide con el destino se guardara hasta guardar todo el recorrido
                        if i == destino:
                            mapa.append(i)
                            # se obtiene el index del valor
                            index: int = y.index(i)
                            comprobacion: int = index - 1
                            # si el siguiente es mayor o igual a 0
                            if comprobacion >= 0:
                                # se cambia el destino por el index
                                return evaluar_ruta(rutas, origen, y[comprobacion], mapa)
                            else:
                                # si es menor osea que ya completo la lista va a usar clave como destino
                                return evaluar_ruta(rutas, origen, clave, mapa)
    # si no coincide nada devuelve false
    return False
if evaluar_ruta(rutas_calles, posicion_inicial, "Parque_Norte", recorrido):
    for numero, i in enumerate(reversed(recorrido), start=1):
        print(f"{numero}: {i}")
else:
    print("destino no encontrado en el mapa brindado")