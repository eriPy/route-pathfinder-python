# representación de un grafo simple
ruta: dict[str, str] = {
    "A": "B",
    "B": "C",
    "C": "D",
    "D": "E"
}
# se le asigna que devuelva la clave que es un str o un None si no encuentra nada
def encontrar_clave(diccionario: dict[str, str], valor: str) -> str | None:
    # el método para encontrar una clave con un valor
    for clave, val in diccionario.items():
        if val == valor:
            return clave
    return None
clave_encontrada = encontrar_clave(ruta, "C")
print(clave_encontrada)
# practicas de encontrar una clave con recursividad guardando las claves por el camino hasta encontrar el origen
ruta_con_recursividad: dict[str, str] = {
    "A": "B",
    "B": "C",
    "C": "D",
    "D": "E",
    "E": "F",
    "F": "G",
    "G": "H",
    "H": "I",
    "I": "J"
}
recorrido: list = [] # lista vacía para cada ruta que se encuentra
def encontrar_ruta(rutas: dict[str, str], origen: str, destino: str, mapa: list) -> bool:
    # cuando el origen sea igual al destino devolverá true, se coloca al principio para que sea la primera opcion
    if destino == origen:
        return True
    for clave, valor in rutas.items():
        if valor == destino: # si se encontró el destino guardara la clave en el camino
            mapa.append(clave)
            # luego se vuelve a llamar la función, pero con un destino distinto el cual será él ultimó valor coincido
            return encontrar_ruta(rutas, origen, clave, mapa)
    # si no encontró nada en el for devuelve None
    return False
if encontrar_ruta(ruta_con_recursividad, "B", "H", recorrido):
    # se usa enumerate start=1 para que mientras los recorra devuelva el turno, y con reversed se recorre al reves
    for posicion, i in enumerate(reversed(recorrido), start=1):
        print(f"{posicion}. {i}")
else:
    print("No se encontró la ruta")