import tkinter as tk
from tkinter import messagebox


def calcular_temps():
    """Calcula las temperaturas a partir del valor ingresado en un campo."""
    celsius = tbCelsius.get().strip()
    fahrenheit = tbFahrenheit.get().strip()
    kelvin = tbKelvin.get().strip()

    if not (celsius or fahrenheit or kelvin):
        messagebox.showwarning("Advertencia", "Debe ingresar un valor en al menos un campo.")
        return

    try:
        if celsius:
            ce = float(celsius)
            fa = (ce * 9 / 5) + 32
            ke = ce + 273.15

        elif fahrenheit:
            fa = float(fahrenheit)
            ce = (fa - 32) * 5 / 9
            ke = ce + 273.15

        elif kelvin:
            ke = float(kelvin)
            ce = ke - 273.15
            fa = (ce * 9 / 5) + 32

        # Mostrar resultados redondeados
        tbCelsius.delete(0, tk.END)
        tbCelsius.insert(0, f"{ce:.2f}")

        tbFahrenheit.delete(0, tk.END)
        tbFahrenheit.insert(0, f"{fa:.2f}")

        tbKelvin.delete(0, tk.END)
        tbKelvin.insert(0, f"{ke:.2f}")

    except ValueError:
        messagebox.showerror("Error", "Debe ingresar un numero valido.")


def limpiar():
    """Limpia los campos de entrada."""
    tbCelsius.delete(0, tk.END)
    tbFahrenheit.delete(0, tk.END)
    tbKelvin.delete(0, tk.END)
    messagebox.showinfo("Limpieza", "Se borraron los valores ingresados.")


# Crear ventana principal
ventana = tk.Tk()
ventana.title("Conversor de Temperaturas")
ventana.geometry("300x250")
ventana.resizable(False, False)

# Etiquetas
lbCelsius = tk.Label(ventana, text="Celsius:", font=("Arial", 11))
lbFahrenheit = tk.Label(ventana, text="Fahrenheit:", font=("Arial", 11))
lbKelvin = tk.Label(ventana, text="Kelvin:", font=("Arial", 11))

lbCelsius.grid(row=0, column=0, padx=10, pady=10, sticky="e")
lbFahrenheit.grid(row=1, column=0, padx=10, pady=10, sticky="e")
lbKelvin.grid(row=2, column=0, padx=10, pady=10, sticky="e")

# Entradas
tbCelsius = tk.Entry(ventana, font=("Arial", 11))
tbFahrenheit = tk.Entry(ventana, font=("Arial", 11))
tbKelvin = tk.Entry(ventana, font=("Arial", 11))

tbCelsius.grid(row=0, column=1, padx=10, pady=10)
tbFahrenheit.grid(row=1, column=1, padx=10, pady=10)
tbKelvin.grid(row=2, column=1, padx=10, pady=10)

# Botones
btnCalcular = tk.Button(ventana, text="Calcular", command=calcular_temps, width=12, bg="#4CAF50", fg="white")
btnLimpiar = tk.Button(ventana, text="Limpiar", command=limpiar, width=12, bg="#f0ad4e", fg="white")
btnSalir = tk.Button(ventana, text="Salir", command=ventana.quit, width=12, bg="#d9534f", fg="white")

btnCalcular.grid(row=3, column=0, columnspan=2, pady=10)
btnLimpiar.grid(row=4, column=0, padx=10, pady=5)
btnSalir.grid(row=4, column=1, padx=10, pady=5)

# Ejecucion de la ventana
ventana.mainloop()

