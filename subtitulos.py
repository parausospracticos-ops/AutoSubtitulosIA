def guardar_srt(segmentos, archivo_salida):

    with open(archivo_salida, "w", encoding="utf-8") as f:

        numero = 1

        for s in segmentos:

            inicio = convertir_tiempo(s.start)
            fin = convertir_tiempo(s.end)

            f.write(f"{numero}\n")
            f.write(f"{inicio} --> {fin}\n")
            f.write(s.text.strip() + "\n\n")

            numero += 1


def convertir_tiempo(segundos):

    horas = int(segundos // 3600)
    minutos = int((segundos % 3600) // 60)
    segundos_restantes = segundos % 60

    return (
        f"{horas:02}:{minutos:02}:"
        f"{int(segundos_restantes):02},"
        f"{int((segundos_restantes % 1) * 1000):03}"
    )
