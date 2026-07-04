from faster_whisper import WhisperModel

print("Cargando modelo...")

modelo = WhisperModel("tiny", device="cpu", compute_type="int8")

print("Modelo cargado correctamente.")
