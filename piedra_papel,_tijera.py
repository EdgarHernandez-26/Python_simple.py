import random
import tkinter as tk

ventana = tk.Tk()
ventana.geometry("400x400")
ventana.title("Juguemos")

opciones = ["piedra", "papel", "tijera"]

tk.Label(ventana,
         text="Introduce tu opción \n[piedra, papel o tijera]:",
         font="Arial, 14",
         fg="#3706fb").pack()
opcion_usuario = tk.Entry(ventana,
                          fg="#fb2306",
                          justify="center",
                          font="Arial, 13")
opcion_usuario.pack(pady=20)



cuadro_compu = tk.Label(ventana,
                        text= "",
                        fg="#fb06e7",
                        font="Arial, 10")
cuadro_compu.pack()

cuadro_resultado = tk.Label(ventana,
                            text="",
                            font="Arial, 19")
cuadro_resultado.pack(fill="y", pady= 25)

def boton():
    compu_opc = random.choice(opciones).lower()
    opcion_computadora = compu_opc
    usuario_opc = opcion_usuario.get().strip().lower()
    if usuario_opc not in opciones:
        cuadro_resultado.config(text= "intenta de nuevo".upper(), fg="black")
        cuadro_compu.config(text="")
    elif usuario_opc == compu_opc:
        cuadro_resultado.config(text= "Empate 😮".upper(), fg="black")
        cuadro_compu.config(text=f"Opción de la computadora: {opcion_computadora}".upper())
    elif usuario_opc == "piedra" and compu_opc == "tijera":
        cuadro_resultado.config(text= "Has ganado ✅🏆".upper(), fg="black")
        cuadro_compu.config(text=f"Opción de la computadora: {opcion_computadora}".upper())
    elif usuario_opc == "tijera" and compu_opc == "papel":
        cuadro_resultado.config(text= "Has ganado ✅🏆".upper(), fg="black")
        cuadro_compu.config(text=f"Opción de la computadora: {opcion_computadora}".upper())
    elif usuario_opc == "papel" and compu_opc == "piedra":
        cuadro_resultado.config(text= "Has ganado ✅🏆".upper(), fg="black")
        cuadro_compu.config(text=f"Opción de la computadora: {opcion_computadora}".upper())
    else:
        cuadro_resultado.config(text= "Has perdido 😔💔".upper(), fg="#C32727")
        cuadro_compu.config(text=f"Opción de la computadora: {opcion_computadora}".upper())
        
tk.Button(ventana,
          text="Juegue",
          fg="#9f5c0a",
          bg="#c6d726",
          font="Arial, 15",
          command=boton,
          cursor="hand2").pack(pady=25)
        

ventana.mainloop()
    