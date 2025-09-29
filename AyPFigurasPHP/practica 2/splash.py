import tkinter as tk
from bienvenido import Bienvenido

class splashScreen:
    def __init__(self):
        self.Vraiz=tk.Tk()
        self.Vraiz.title("hola")
        self.Vraiz.geometry("400x400")

    #cargar imagen 
        imagen=tk.PhotoImage(file="imagenes/imagen.png")
        imagen= imagen.subsample(2)
        lbl_imagen=tk.Label(self.Vraiz, image=imagen)
        lbl_imagen.pack(pady=20)
        self.Vraiz.after(4000, self.cerrar)
        self.Vraiz.mainloop()
     #metodo para cerrar ventana
    def cerrar(self):
        self.Vraiz.destroy()
        Bienvenido()

if __name__ =="__main__":
    splashScreen()