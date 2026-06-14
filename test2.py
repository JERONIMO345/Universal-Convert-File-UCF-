import tkinter as tk

def on_click():
    print("¡Botón redondo presionado!")

def crear_boton_redondeado(canvas, x, y, width, height, radius, color, text, command):
    # Dibujar fondo con esquinas redondeadas
    canvas.create_oval(x, y, x + 2 * radius, y + 2 * radius, fill=color, outline=color)
    canvas.create_oval(x + width - 2 * radius, y, x + width, y + 2 * radius, fill=color, outline=color)
    canvas.create_oval(x, y + height - 2 * radius, x + 2 * radius, y + height, fill=color, outline=color)
    canvas.create_oval(x + width - 2 * radius, y + height - 2 * radius, x + width, y + height, fill=color, outline=color)
    canvas.create_rectangle(x + radius, y, x + width - radius, y + height, fill=color, outline=color)
    canvas.create_rectangle(x, y + radius, x + width, y + height - radius, fill=color, outline=color)
    
    # Agregar texto
    boton = canvas.create_text(x + width / 2, y + height / 2, text=text, fill="white", font=("Arial", 14))

    # Asociar acción
    def clic(event):
        command()

    canvas.tag_bind(boton, "<Button-1>", clic)

root = tk.Tk()
root.title("Botón con Bordes Redondeados")

canvas = tk.Canvas(root, width=300, height=200, bg="white")
canvas.pack()

crear_boton_redondeado(canvas, 50, 50, 150, 50, 20, "blue", "Click Aquí", on_click)

root.mainloop()
