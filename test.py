import ttkbootstrap as ttk
import tkinter as tk
from tkinter import *
from ttkbootstrap.constants import *

root = ttk.Window(themename="darkly")
root.title("Estilo Moderno con ttkbootstrap")

boton = ttk.Button(root, text="Botón Moderno", bootstyle=SUCCESS, command=lambda: print("¡Moderno!"))
boton.pack(pady=20)

root.mainloop()
