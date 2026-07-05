import os
import re
from pathlib import Path

REGEX_LOG = r"^\[(INFO|WARNING|ERROR)\]\s*(\d{4}-\d{2}-\d{2})?\s*(.*)$"


def buscar_logs(carpeta):
    """Busca archivos de log en una carpeta, priorizando .log y .txt."""
    if not os.path.isdir(carpeta):
        return []

    extensiones = {".log", ".txt"}
    archivos = []
    for entry in os.listdir(carpeta):
        ruta = os.path.join(carpeta, entry)
        if os.path.isfile(ruta) and os.path.splitext(entry)[1].lower() in extensiones:
            archivos.append(ruta)
    return sorted(archivos)


def analizar_carpeta(carpeta):
    """Analiza todos los logs encontrados en una carpeta."""
    estadisticas = {
        "total_eventos": 0,
        "contador_por_tipo": {"INFO": 0, "WARNING": 0, "ERROR": 0},
        "lineas_mal_formateadas": 0,
        "eventos_fecha_invalida": 0,
        "archivos_procesados": [],
        "problemas_por_archivo": {},
    }

    archivos = buscar_logs(carpeta)
    estadisticas["archivos_procesados"] = archivos

    for archivo in archivos:
        problemas = []
        with open(archivo, "r", encoding="utf-8", errors="ignore") as fh:
            for idx, linea in enumerate(fh, start=1):
                raw_line = linea.rstrip("\n")
                if not raw_line.strip():
                    continue

                match = re.match(REGEX_LOG, raw_line)
                if not match:
                    estadisticas["lineas_mal_formateadas"] += 1
                    problemas.append((idx, raw_line, "Línea mal formateada o incompleta"))
                    continue

                severidad = match.group(1)
                fecha = match.group(2)
                mensaje = match.group(3)

                if not severidad or not mensaje:
                    estadisticas["lineas_mal_formateadas"] += 1
                    problemas.append((idx, raw_line, "Línea mal formateada o incompleta"))
                    continue

                if not fecha or len(fecha) != 10 or fecha[4] != "-" or fecha[7] != "-":
                    estadisticas["eventos_fecha_invalida"] += 1
                    estadisticas["contador_por_tipo"][severidad] += 1
                    problemas.append((idx, raw_line, "Evento con fecha inválida"))
                    continue

                estadisticas["total_eventos"] += 1
                estadisticas["contador_por_tipo"][severidad] += 1

        if problemas:
            estadisticas["problemas_por_archivo"][archivo] = problemas

    return estadisticas


def guardar_snapshot_logs(carpeta, out_folder="tests", out_filename="collected_logs.txt"):
    """Concatena los archivos de log encontrados en `carpeta` y los guarda
    en un archivo de texto dentro de `out_folder/out_filename`.

    Devuelve la ruta completa del archivo generado.
    """
    archivos = buscar_logs(carpeta)
    if not archivos:
        return None

    Path(out_folder).mkdir(parents=True, exist_ok=True)
    out_path = os.path.join(out_folder, out_filename)

    with open(out_path, "w", encoding="utf-8") as out_f:
        for archivo in archivos:
            out_f.write(f"--- FILE: {archivo} ---\n")
            try:
                with open(archivo, "r", encoding="utf-8", errors="ignore") as fh:
                    for linea in fh:
                        out_f.write(linea)
            except Exception:
                out_f.write("[ERROR READING FILE]\n")
            out_f.write("\n")

    return os.path.abspath(out_path)
