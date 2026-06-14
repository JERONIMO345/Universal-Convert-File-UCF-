from pydub import AudioSegment
from tkinter import messagebox

def Main_Audio(path_file_input, path_file_output, format):
    try:
        audio = AudioSegment.from_file(path_file_input)
        audio.export(path_file_output, format=format)
        print("Convertido exitosamente :D")
        messagebox.showinfo("Successfully", "Successfully converted file ✅")
    except Exception as e:
        print(f"Error {e}")
        messagebox.showerror("¡Error!", e)

"""
Formatos soportados salida:
- wav
- mp3
- ogg
- flac
- aiff
- m4a
- opus"""