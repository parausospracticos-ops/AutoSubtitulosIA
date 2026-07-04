from faster_whisper import WhisperModel

modelo = WhisperModel(
    "tiny",
    device="cpu",
    compute_type="int8"
)

def transcribir(video):

    segmentos, info = modelo.transcribe(
        video,
        beam_size=1
    )

    return segmentos
