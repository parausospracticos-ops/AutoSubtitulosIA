from transcriptor import transcribir
import customtkinter as ctk
from tkinter import filedialog

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("AutoSubtítulos IA")
        self.geometry("1000x650")
        self.video = None

        # Barra lateral
        self.menu = ctk.CTkFrame(self, width=220)
        self.menu.pack(side="left", fill="y")

        self.titulo = ctk.CTkLabel(
            self.menu,
            text=" AutoSubtítulos IA",
            font=("Arial", 22, "bold")
        )
        self.titulo.pack(pady=25)

        self.btn_video = ctk.CTkButton(
            self.menu,
            text="Seleccionar Video",
            command=self.seleccionar_video
        )
        self.btn_video.pack(pady=10, padx=20)

        self.btn_subtitulos = ctk.CTkButton(
            self.menu,
            text="Generar Subtítulos",
            state="disabled"
        )
        self.btn_subtitulos.pack(pady=10, padx=20)

        # Área principal
        self.contenido = ctk.CTkFrame(self)
        self.contenido.pack(side="right", fill="both", expand=True)

        self.estado = ctk.CTkLabel(
            self.contenido,
            text="Selecciona un video para comenzar",
            font=("Arial", 18)
        )
        self.estado.pack(pady=40)

        self.ruta = ctk.CTkTextbox(self.contenido, height=100)
        self.ruta.pack(fill="x", padx=30)

        self.barra = ctk.CTkProgressBar(self.contenido)
        self.barra.pack(fill="x", padx=30, pady=30)
        self.barra.set(0)

def seleccionar_video(self):
    archivo = filedialog.askopenfilename(
        filetypes=[
            ("Videos", "*.mp4 *.mkv *.avi *.mov *.webm")
        ]
    )

    if archivo:
        self.video = archivo

        self.ruta.delete("1.0", "end")
        self.ruta.insert("end", archivo)

        self.estado.configure(text="✅ Video cargado")

        self.btn_subtitulos.configure(
            state="normal",
            command=self.generar_subtitulos
        )


def generar_subtitulos(self):

    self.estado.configure(text="🤖 Transcribiendo...")

    texto = transcribir(self.video)

    self.ruta.delete("1.0", "end")
    self.ruta.insert("end", texto)

    self.estado.configure(text="✅ Transcripción terminada")
    
app = App()
app.mainloop()
