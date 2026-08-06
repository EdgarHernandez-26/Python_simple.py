import tkinter as tk

#Crear la pantalla
ventana = tk.Tk()
ventana.geometry("400x400")
ventana.title("Calcualdora")

#Crear un label
tk.Label(ventana,
         text="Introduce el ejercicio",
         font="Cambria, 18",
         fg="#15bd42").pack(pady=15)


#crear el cuadro para escribir el ejercicio
cuadro_ejercicio = tk.Entry(ventana,
                            fg="#4a13c9",
                            font="Cambria, 15",
                            justify="center")
cuadro_ejercicio.pack()

#crear un label en donde se mostrará el resultado al clicarle al boton
cuadro_resultado = tk.Label(ventana,
                            text="",
                            font="Tahoma, 15")
cuadro_resultado.pack(pady=20)

#crear la función para el boton
def boton():
    ejercicio_escrito = str(cuadro_ejercicio.get().strip())
    for n in ejercicio_escrito:
        if n == "*":
            ubicación = ejercicio_escrito.index("*")
            num1 = float(ejercicio_escrito[0:ubicación])
            num2 = float(ejercicio_escrito[ubicación+1:])
            cuadro_resultado.config(text=(round(num1 * num2, 2)))
            return
        elif n == "+":
            ubicación = ejercicio_escrito.index("+")
            num1 = float(ejercicio_escrito[0:ubicación])
            num2 = float(ejercicio_escrito[ubicación+1:])
            cuadro_resultado.config(text=round(num1 + num2, 2))
            return
        elif n == "-":
            ubicación = ejercicio_escrito.index("-")
            num1 = float(ejercicio_escrito[0:ubicación])
            num2 = float(ejercicio_escrito[ubicación+1:])
            cuadro_resultado.config(text=round(num1 - num2, 2))
            return
        elif n == "/":
            ubicación = ejercicio_escrito.index("/")
            num1 = float(ejercicio_escrito[0:ubicación])
            num2 = float(ejercicio_escrito[ubicación+1:])
            if num2 == 0:
                cuadro_resultado.config(text="Número no puede ser divido entre 0")
            else:
                cuadro_resultado.config(text=round(num1 / num2, 2))
            return
        else:
            cuadro_resultado.config(text="Intenta de nuevo")
            
tk.Button(ventana,
          text="resolver",
          command=boton,
          cursor="hand2",
          font="Tahoma, 15").pack()





ventana.mainloop()