import os
import streamlit as st
from core.log_manager import analizar_carpeta, buscar_logs, guardar_snapshot_logs


def render_log_viewer():
    """Renderiza una vista dedicada al monitoreo de logs de la propia aplicación."""
    st.subheader("Monitoreo de logs")
    st.write("Esta vista revisa automáticamente los archivos de log de la carpeta actual del proyecto.")

    carpeta_actual = os.getcwd()
    archivos = buscar_logs(carpeta_actual)

    if not archivos:
        st.info("No se encontraron archivos de log en la carpeta actual.")
        return

    estadisticas = analizar_carpeta(carpeta_actual)

    st.success("Se detectaron logs en la carpeta actual")
    st.write("### Archivos detectados")
    for archivo in archivos:
        st.write(f"- {archivo}")

    st.write("### Resumen")
    st.write(f"Total de eventos procesados: {estadisticas['total_eventos']}")
    st.write(f"Conteo por tipo: {estadisticas['contador_por_tipo']}")
    st.write(f"Líneas mal formateadas: {estadisticas['lineas_mal_formateadas']}")
    st.write(f"Eventos con fecha inválida: {estadisticas['eventos_fecha_invalida']}")
    st.write(f"Archivos procesados: {len(estadisticas['archivos_procesados'])}")

    # Manual refresh control
    if st.button("Refresh logs"):
        estadisticas = analizar_carpeta(carpeta_actual)
        st.experimental_rerun()

    # Save snapshot control
    if st.button("Guardar snapshot de logs en tests/"):
        saved = guardar_snapshot_logs(carpeta_actual)
        if saved:
            st.success(f"Snapshot guardado en: {saved}")
        else:
            st.warning("No se encontraron archivos de log para guardar.")

    # Mostrar problemas por archivo en expanders
    if estadisticas.get("problemas_por_archivo"):
        st.write("### Problemas detectados por archivo")
        for archivo, problemas in estadisticas["problemas_por_archivo"].items():
            with st.expander(f"{archivo} — {len(problemas)} problemas"):
                for numero, linea, motivo in problemas:
                    st.write(f"{numero}: {linea} — {motivo}")
    else:
        st.info("No se encontraron líneas problemáticas en los archivos procesados.")
