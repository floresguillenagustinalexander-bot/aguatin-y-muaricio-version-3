from tkinter import *
ventana = Tk()
ventana.title("Centro de Adopcion de Mascotas")
ventana.geometry("500x500")
ventana.config(bg="#DFF6FF")
mascotas = {
    "Perros": [
        "Max - Labrador - 3 años - Jugueton y amigable",
        "Rocky - Pastor Aleman - 2 años - Protector y obediente",
        "Toby - Pug - 1 año - Cariñoso y tranquilo",
        "Zeus - Husky - 4 años - Activo y fuerte",
        "Huesos - Golden Retriever - 5 años - Muy sociable"
    ],
    "Gatos": [
        "Michi - Siames - 2 años - Cariñoso y jugueton",
        "Coco - Persa - 3 años - Tranquila y elegante",
        "Simba - Naranja - 1 año - Activo y curioso",
        "Panfilo - Angora - 4 años - Muy amigable",
        "Pancho - Mestizo - 2 años - Dulce y tranquila"
    ]
}
def mostrar():
    lista.delete(0, END)
    detalles.config(text="")
    resultado.config(text="")
    categoria = variable.get()
    for mascota in mascotas[categoria]:
        nombre = mascota.split(" - ")[0]
        lista.insert(END, nombre)
def ver_detalles(event):
    seleccion = lista.curselection()
    if seleccion:
        indice = seleccion[0]
        categoria = variable.get()
        detalles.config(text=mascotas[categoria][indice])
def adoptar():
    seleccion = lista.curselection()

    if seleccion:
        nombre = lista.get(seleccion[0])
        resultado.config(text="Has adoptado a " + nombre)
    else:
        resultado.config(text="Selecciona una mascota")
titulo = Label(
    ventana,
    text="CENTRO DE ADOPCION",
    font=("Arial", 18, "bold"),
    bg="#DFF6FF"
)
titulo.pack(pady=10)
variable = StringVar()
variable.set("Perros")
menu = OptionMenu(ventana, variable, "Perros", "Gatos")
menu.pack(pady=5)
boton_mostrar = Button(
    ventana,
    text="Mostrar Mascotas",
    command=mostrar
)
boton_mostrar.pack(pady=5)
lista = Listbox(
    ventana,
    width=40,
    height=8,
    font=("Arial", 11)
)
lista.pack(pady=10)
lista.bind("<<ListboxSelect>>", ver_detalles)
detalles = Label(
    ventana,
    text="Selecciona una mascota para ver sus caracteristicas",
    font=("Arial", 11),
    bg="#DFF6FF",
    wraplength=450
)
detalles.pack(pady=10)
boton_adoptar = Button(
    ventana,
    text="Adoptar",
    command=adoptar
)
boton_adoptar.pack(pady=5)
resultado = Label(
    ventana,
    text="",
    font=("Arial", 12, "bold"),
    bg="#DFF6FF"
)
resultado.pack(pady=10)
ventana.mainloop()
