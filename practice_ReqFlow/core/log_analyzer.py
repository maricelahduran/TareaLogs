import re
from pathlib import Path

REGEX_LOG = r"^\[(INFO|WARNING|ERROR)\]\s*(\d{4}-\d{2}-\d{2})?\s*(.*)$"


def cargar_archivo(ruta_archivo):
    """Lee un archivo de logs y devuelve sus líneas."""
    try:
        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            return archivo.readlines()
    except FileNotFoundError:
        raise FileNotFoundError(f"No se encontró el archivo: {ruta_archivo}")


def procesar_linea(linea, estadisticas):
    """Procesa una línea de log según las reglas de validación."""
    linea = linea.rstrip("\n")
    if not linea.strip():
        return estadisticas

    match = re.match(REGEX_LOG, linea)
    if not match:
        estadisticas["lineas_mal_formateadas"] += 1
        return estadisticas

    severidad = match.group(1)
    fecha = match.group(2)
    mensaje = match.group(3)

    if not severidad or not mensaje:
        estadisticas["lineas_mal_formateadas"] += 1
        return estadisticas

    if not fecha:
        estadisticas["eventos_fecha_invalida"] += 1
        estadisticas["contador_por_tipo"][severidad] += 1
        return estadisticas

    if len(fecha) != 10 or fecha[4] != "-" or fecha[7] != "-":
        estadisticas["eventos_fecha_invalida"] += 1
        estadisticas["contador_por_tipo"][severidad] += 1
        return estadisticas

    estadisticas["total_eventos"] += 1
    estadisticas["contador_por_tipo"][severidad] += 1
    return estadisticas


def analizar_archivo(ruta_archivo):
    """Analiza completamente un archivo de logs y devuelve estadísticas."""
    estadisticas = {
        "total_eventos": 0,
        "contador_por_tipo": {"INFO": 0, "WARNING": 0, "ERROR": 0},
        "lineas_mal_formateadas": 0,
        "eventos_fecha_invalida": 0,
    }

    try:
        lineas = cargar_archivo(ruta_archivo)
    except FileNotFoundError:
        raise

    if not lineas or all(not linea.strip() for linea in lineas):
        return estadisticas

    for linea in lineas:
        procesar_linea(linea, estadisticas)

    return estadisticas
