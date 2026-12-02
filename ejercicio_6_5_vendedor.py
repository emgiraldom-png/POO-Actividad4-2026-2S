"""
Ejercicio 6.5 - Lanzamiento de excepciones (Bermón, pág. 406) con interfaz gráfica.
Clase Vendedor (nombre, apellidos, edad). verificar_edad() lanza ValueError si el
vendedor es menor de 18 años o si la edad no está entre 0 y 120.

Ejercicio propuesto (pág. 411):
- El constructor lanza una excepción (nombre o apellidos vacíos) y la ventana la detecta.
- Clase TablaASCII con get(simbolo) y set(simbolo, numero) que lanzan excepciones
  cuando el símbolo no existe o el parámetro es nulo/vacío.

Autor: Emmanuel Giraldo Monsalve
"""
import tkinter as tk
from tkinter import messagebox, ttk


class Vendedor:
    def __init__(self, nombre: str, apellidos: str):
        # Ejercicio propuesto: el constructor lanza una excepción
        if not nombre or not apellidos:
            raise ValueError("El nombre y los apellidos del vendedor son obligatorios.")
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = 0

    def verificar_edad(self, edad: int) -> None:
        if edad < 18:
            raise ValueError("El vendedor debe ser mayor de 18 años.")
        if 0 <= edad < 120:
            self.edad = edad
        else:
            raise ValueError("La edad no puede ser negativa ni mayor a 120.")

    def imprimir(self) -> str:
        return (f"Nombre del vendedor = {self.nombre}\n"
                f"Apellidos del vendedor = {self.apellidos}\n"
                f"Edad del vendedor = {self.edad}")


class TablaASCII:
    """Ejercicio propuesto: asocia símbolos con su valor numérico."""

    def __init__(self):
        self.tabla = {chr(i): i for i in range(32, 127)}

    def get(self, simbolo: str) -> int:
        if simbolo is None or simbolo == "":
            raise ValueError("El símbolo no puede ser nulo.")
        if simbolo not in self.tabla:
            raise KeyError(f"El símbolo '{simbolo}' no existe en la tabla.")
        return self.tabla[simbolo]

    def set(self, simbolo: str, numero: int) -> None:
        if simbolo is None or simbolo == "":
            raise ValueError("El símbolo no puede ser nulo.")
        if len(simbolo) != 1:
            raise ValueError("El símbolo debe ser un único carácter.")
        if not 0 <= numero <= 255:
            raise ValueError("El número debe estar entre 0 y 255.")
        self.tabla[simbolo] = numero


class VentanaVendedor:
    def __init__(self, raiz: tk.Tk):
        self.raiz = raiz
        self.tabla = TablaASCII()
        raiz.title("Vendedores")
        raiz.resizable(False, False)
        pestanas = ttk.Notebook(raiz)
        pestanas.pack(padx=10, pady=10)

        # --- pestaña Vendedor
        p1 = tk.Frame(pestanas, padx=12, pady=10)
        pestanas.add(p1, text="Registrar vendedor")
        self.campos = {}
        for i, etiqueta in enumerate(["Nombre", "Apellidos", "Edad"]):
            tk.Label(p1, text=f"{etiqueta}:").grid(row=i, column=0, sticky="w", pady=4)
            e = tk.Entry(p1, width=26)
            e.grid(row=i, column=1, pady=4)
            self.campos[etiqueta] = e
        tk.Button(p1, text="Registrar", bg="#4CAF50", fg="white", command=self.registrar) \
            .grid(row=3, column=0, columnspan=2, pady=8)
        self.resultado = tk.Label(p1, text="", justify="left", font=("Courier", 10))
        self.resultado.grid(row=4, column=0, columnspan=2, sticky="w")

        # --- pestaña Tabla ASCII
        p2 = tk.Frame(pestanas, padx=12, pady=10)
        pestanas.add(p2, text="Tabla ASCII")
        tk.Label(p2, text="Símbolo:").grid(row=0, column=0, sticky="w", pady=4)
        self.simbolo = tk.Entry(p2, width=8)
        self.simbolo.grid(row=0, column=1, sticky="w")
        tk.Label(p2, text="Número:").grid(row=1, column=0, sticky="w", pady=4)
        self.numero = tk.Entry(p2, width=8)
        self.numero.grid(row=1, column=1, sticky="w")
        tk.Button(p2, text="get(símbolo)", command=self.consultar).grid(row=2, column=0, pady=8, padx=2)
        tk.Button(p2, text="set(símbolo, número)", command=self.asignar).grid(row=2, column=1, pady=8, padx=2)
        self.resultado_ascii = tk.Label(p2, text="", font=("Courier", 10))
        self.resultado_ascii.grid(row=3, column=0, columnspan=2, sticky="w")

    def registrar(self):
        try:
            vendedor = Vendedor(self.campos["Nombre"].get().strip(), self.campos["Apellidos"].get().strip())
            edad = int(self.campos["Edad"].get())
            vendedor.verificar_edad(edad)
        except ValueError as e:
            mensaje = str(e) if "invalid literal" not in str(e) else "La edad debe ser un número entero."
            self.resultado.config(text="")
            messagebox.showerror("Excepción: argumento ilegal", mensaje)
            return
        self.resultado.config(text=vendedor.imprimir())

    def consultar(self):
        try:
            valor = self.tabla.get(self.simbolo.get())
            self.resultado_ascii.config(text=f"'{self.simbolo.get()}' = {valor}")
        except (ValueError, KeyError) as e:
            messagebox.showerror("Excepción", str(e).strip("'\""))

    def asignar(self):
        try:
            self.tabla.set(self.simbolo.get(), int(self.numero.get()))
            self.resultado_ascii.config(text=f"Se asoció '{self.simbolo.get()}' con {self.numero.get()}")
        except ValueError as e:
            mensaje = str(e) if "invalid literal" not in str(e) else "El número debe ser entero."
            messagebox.showerror("Excepción", mensaje)


def main():
    raiz = tk.Tk()
    VentanaVendedor(raiz)
    raiz.mainloop()


if __name__ == "__main__":
    main()
