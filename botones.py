from tkinter import ttk
from tkinter import *
from tkinter import Image
import tkinter as tk
from tkinter import filedialog
import formatos

change = True

def CreateButtonImage(window, name, funcion, x, y, wth, hth, img):
    button = tk.Button(window, text=name, command=funcion, height=hth, width=wth)
    button.config(image=img)
    button.place(x=x, y=y)

def SelectFormat(index):
    crter = formatos.formatos[index].find(".")
    print(formatos.formatos[index][crter:-1])


def CreateButton(window,name, funcion, x, y, wth,):
    button = ttk.Button(window, text=name, command=funcion, width=wth)
    button.place(x=x, y=y)
    return name

def CreateButtonFormat(name, funcion, x, y, id):
    button = ttk.Button(text=name, command=funcion)
    button.place(x=x, y=y)
    return id

def CreateDropDown(x, y, index, text, set_value):
    global ddown
    global opciones
    global opciones_names
    opciones = formatos.formatos_texto
    opciones_names = opciones.keys()
    print(opciones["Markdown(.md)"])
    if text == True:
        ddown = ttk.Combobox(state="readonly", values=list(opciones.keys()))
        ddown.place(x=x, y=y)
    else:
        ddown = ttk.Combobox(state="readonly", values=formatos.all_formats[index])
        ddown.place(x=x, y=y)

    ddown.config(width=20)
    ddown.set(set_value)

def CreateText(txt, present, x, y):
    text = Label(text=f"{present}: {txt}")
    text.place(x=x, y=y)

def Printt(txt):
    global selected_final
    global selected_final_txt
    selected = ddown.get()
    selected_txt = ddown.get()
    if txt == True:
        selected_final_txt = opciones[selected]
        print(selected_txt)
    else:
        print("-----------------")
        print(selected)
        formatt = selected.find(".")
        selected_final = selected[formatt+1:-1]
        print(selected_final)
        print("-----------------")