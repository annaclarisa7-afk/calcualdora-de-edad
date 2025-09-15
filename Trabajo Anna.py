import tkinter as tk

# Función para calcular la edad
def calcular_edad():
    try:
        # Obtener el valor ingresado en la caja de texto
        anio_nacimiento = int(entry_anio.get())
        # Año actual fijo (2025)
        anio_actual = 2025
        edad = anio_actual - anio_nacimiento

        # Mostrar el resultado en la etiqueta
        label_resultado.config(text=f"Tienes aproximadamente {edad} años.")
    except ValueError:
        # Si el usuario no ingresa un número válido
        label_resultado.config(text="Por favor, ingresa un año válido.")

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Calculadora de Edad")

# Etiqueta de instrucción
label_instruccion = tk.Label(ventana, text="Año de nacimiento:")
label_instruccion.grid(row=0, column=0, padx=10, pady=10)

# Caja de texto (Entry)
entry_anio = tk.Entry(ventana)
entry_anio.grid(row=0, column=1, padx=10, pady=10)

# Botón para calcular
boton_calcular = tk.Button(ventana, text="Calcular Edad", command=calcular_edad)
boton_calcular.grid(row=1, column=0, columnspan=2, pady=10)

# Etiqueta para mostrar el resultado
label_resultado = tk.Label(ventana, text="")
label_resultado.grid(row=2, column=0, columnspan=2, pady=10)

# Iniciar la aplicación
ventana.mainloop()