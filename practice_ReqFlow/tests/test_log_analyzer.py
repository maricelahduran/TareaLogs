from pathlib import Path

from core.log_analyzer import analizar_archivo


def test_analiza_archivo_con_lineas_validas_e_invalidas(tmp_path):
    archivo = tmp_path / "logs.txt"
    archivo.write_text(
        "[INFO] 2024-05-01 Usuario logueado\n"
        "[ERROR] 2024-13-40 Error de ejemplo\n"
        "[WARNING] 2024-05-02 Aviso\n"
        "[INFO] Falta fecha\n"
        "[INFO] 2024-05-03\n",
        encoding="utf-8",
    )

    estadisticas = analizar_archivo(str(archivo))

    assert estadisticas["total_eventos"] == 4
    assert estadisticas["contador_por_tipo"]["INFO"] == 2
    assert estadisticas["contador_por_tipo"]["WARNING"] == 1
    assert estadisticas["contador_por_tipo"]["ERROR"] == 1
    assert estadisticas["lineas_mal_formateadas"] == 1
    assert estadisticas["eventos_fecha_invalida"] == 2


def test_archivo_vacio_devuelve_estadisticas_cero(tmp_path):
    archivo = tmp_path / "vacio.log"
    archivo.write_text("", encoding="utf-8")

    estadisticas = analizar_archivo(str(archivo))

    assert estadisticas["total_eventos"] == 0
    assert estadisticas["contador_por_tipo"] == {"INFO": 0, "WARNING": 0, "ERROR": 0}
    assert estadisticas["lineas_mal_formateadas"] == 0
    assert estadisticas["eventos_fecha_invalida"] == 0
