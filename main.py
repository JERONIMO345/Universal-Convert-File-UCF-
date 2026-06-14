from tkinter import ttk
from tkinter import *
from tkinter import filedialog
from tkinter import messagebox
import os
import botones
import formatos
import formatos_entrada
import audio_mode
import text_mode
import videos_mode.video_mode as vm
import time
import tkinter as tk
import webbrowser

from PIL import Image

archivo = ""

convertir = False

y_pos = 170
y_pos2 = 170
y_pos3 = 170
x_pos = 10

run = True

index = 7
index2 = 14

global formato

formato = ""

def Saludar():
    print("Hola mundo")

def Salir():
    ventana.quit()

def File():
    global formats
    formats = 0
    if formatos.mode == 0:
        messagebox.showinfo("¡OJO!", "Select mode")
    elif formatos.mode == 1:
        formats = formatos_entrada.imagen
        OpenFile()
    elif formatos.mode == 2:
        formats = formatos_entrada.audio
        OpenFile()
    elif formatos.mode == 3:
        formats = formatos_entrada.texto
        OpenFile()
    elif formatos.mode == 4:
        formats = formatos_entrada.video
        OpenFile()
    

def OpenFile():
    global archivo
    archivo = filedialog.askopenfilename(title="Select file", filetypes=(formats))
    if archivo:
        name_file = os.path.basename(archivo)
        print(f"Este es el archivo que seleccionaste: {archivo}")
        print(f"Y el nombre del archivo es este: {name_file}")
        botones.change = False
        time.sleep(0.1)
        botones.change = True

    if botones.change == True:
        botones.CreateText(name_file, "Input file", 80, 40)

def FindFile():
    KnowFormat()
    global file

    if txt == True:
        file = filedialog.asksaveasfile(
            title="Save file",
            defaultextension = formato,
            filetypes=[(botones.selected_final_txt, ".")]
        )
    else:
        print("No estamos en el modo texto.")
        file = filedialog.asksaveasfile(
            title="Save file",
            defaultextension = formato,
            filetypes=[(botones.selected_final, ".")]
        )

    botones.change = False
    time.sleep(0.1)
    botones.change = True
    print(file.name)

    if botones.change == True:
        botones.CreateText(file.name, "Output_file", 80, 60)

def Save():
    if formatos.mode == 0:
        messagebox.showinfo("¡OJO!", "Select mode")
    elif formatos.mode == 1:
        FindFile()
        Convertir_Image(ruta_archivo_nuevo= archivo)
    elif formatos.mode == 2:
        FindFile()
        if botones.selected_final == "m4a":
            botones.selected_final = "mp4"
            print(botones.selected_final)
    
        audio_mode.Main_Audio(archivo, file.name + "." + botones.selected_final, botones.selected_final)
    elif formatos.mode == 3:
        FindFile()
        text_mode.Main_Text(archivo, botones.selected_final_txt, file.name + "." + botones.selected_final_txt)
    elif formatos.mode == 4:
        FindFile()
        vm.Main_Video(archivo, file.name + "." + botones.selected_final, botones.selected_final)

def Convertir_Image(ruta_archivo_nuevo):
    formato = botones.selected_final
    print("---------------")
    print(formato)
    print(ruta_archivo_nuevo)
    print("---------------")
    try:
        imagen_cambiada = Image.open(ruta_archivo_nuevo)
        print("Imagen abierta")

        nombre_sin_extension = ruta_archivo_nuevo.rsplit(".", 1)[0]
        print("Imagen separada")
        print(nombre_sin_extension)
        archivo_nuevo = f"{nombre_sin_extension}.{formato}"
        print("Imagen renovada")
        print(archivo_nuevo)
        imagen_cambiada.convert("RGB").save(f"{file.name}.{formato}", format=formato.upper())
        print(file.name)
        print("Imagen guardada")
        print("Imagen convertida exitosamente")
        messagebox.showinfo("Successfully", "Successfully converted file ✅")
    except Exception as e:
        print(f"Error: {e}")
        messagebox.showerror("¡Error!", e)


def KnowFormat():
    if formatos.mode == 3:
        botones.Printt(True)
    else:
        botones.Printt(False)

def SelectModeImage():
    print(formatos.mode)
    formatos.mode = 1
    dd()
    print(formatos.mode)

def SelectModeAudio():
    print(formatos.mode)
    formatos.mode = 2
    dd()
    print(formatos.mode)

def SelectModeTxt():
    print(formatos.mode)
    formatos.mode = 3
    dd()
    print(formatos.mode)

def SelectModeVideo():
    print(formatos.mode)
    formatos.mode = 4
    dd()
    print(formatos.mode)

def ReportBug():
    webbrowser.open_new_tab("https://codebloggbro.blogspot.com/2025/01/universal-convert-file-ucf.html")


ventana = Tk()
ventana.title("Universal Convert Files")
ventana.iconphoto(True, PhotoImage(file="c:/Users/HP/Desktop/app/app/UCF.png"))
ventana.config(width="306", height="180")
ventana.resizable(0, 0)

button_donate = ttk.Button(text="Report Error", command=ReportBug)
button_donate.place(y=145, x=25)
button_donate.config(width=40)


def OpenWindowMode():
    ventana_mode = Tk()
    ventana_mode.title("What do you want to convert?")
    ventana_mode.config(width="340", height="130")
    ventana_mode.resizable(0, 0)

    botones.CreateButton(ventana_mode, "Image", SelectModeImage, 0, 0, 40)
    botones.CreateButton(ventana_mode, "Sound", SelectModeAudio, 0, 32, 40)
    botones.CreateButton(ventana_mode, "Text", SelectModeTxt, 0, 64, 40)
    botones.CreateButton(ventana_mode, "Video", SelectModeVideo, 0, 96, 40)
    
botones.CreateButton(ventana, "Convert file", Save, 118, 110, 10)
botones.CreateButton(ventana, "Select mode", OpenWindowMode, 229, 110, 10)
botones.CreateButton(ventana, "Open file", File, 5, 110, 10)

def dd():
    global value
    global index
    global draw
    global txt
    draw = True
    value = "Select format"
    index = 0
    txt = False

    if formatos.mode == 0:
        index = 4
    elif formatos.mode == 1:
        index = 0
        txt = False
        draw = False
        time.sleep(0.1)
        draw = True
    elif formatos.mode == 2:
        index = 2
        txt = False
        draw = False
        time.sleep(0.1)
        draw = True
    elif formatos.mode == 3:
        index = 1
        txt = True
        draw = False
        time.sleep(0.1)
        draw = True
    elif formatos.mode == 4:
        index = 3
        txt = False
        draw = False
        time.sleep(0.1)
        draw = True

    print(txt)

    if draw == True:
        if txt == True:
            botones.CreateDropDown(80, 10, index, True, value)
        else:
            botones.CreateDropDown(80, 10, index, False, value)

dd()

ventana.mainloop()