"""
Ejercicio 6.7 - Validación de campos (Bermón, pág. 418) con interfaz gráfica.
Un EquipoMaratonProgramacion (nombre, universidad, lenguaje, tamaño) tiene entre
2 y 3 programadores. Se valida que los nombres y apellidos sean solo texto y de
menos de 20 caracteres, y se lanza una excepción si el equipo está lleno.

Ejercicio propuesto (pág. 425): validar una contraseña (mínimo 8 caracteres, sin
espacios, con una minúscula, una mayúscula, un número y un carácter especial,
ingresada dos veces), lanzando excepciones si no se cumple.

Autor: Emmanuel Giraldo Monsalve
"""
import tkinter as tk
from tkinter import messagebox, ttk


class Programador:
    def __init__(self, nombre: str, apellidos: str):
        self.nombre = nombre
        self.apellidos = apellidos


class EquipoMaratonProgramacion:
    MAXIMO = 3
    MINIMO = 2

    def __init__(self, nombre_equipo: str, universidad: str, lenguaje_programacion: str):
        self.nombre_equipo = nombre_equipo
        self.universidad = universidad
        self.lenguaje_programacion = lenguaje_programacion
        self.programadores = []
        self.tamano_equipo = 0

    def esta_lleno(self) -> bool:
        return self.tamano_equipo == self.MAXIMO

    def esta_completo(self) -> bool:
        return self.tamano_equipo >= self.MINIMO

    def anadir(self, programador: Programador) -> None:
        if self.esta_lleno():
            raise OverflowError("El equipo está completo. No se pudo agregar programador.")
        self.programadores.append(programador)
        self.tamano_equipo += 1

    @staticmethod
    def validar_campo(campo: str) -> None:
        if not campo:
            raise ValueError("El campo no puede estar vacío.")
        if any(c.isdigit() for c in campo):
            raise ValueError("El nombre no puede tener dígitos.")
        if len(campo) >= 20:
            raise ValueError("La longitud debe ser inferior a 20 caracteres.")


class ContrasenaInvalida(Exception):
    """Excepción propia para el ejercicio propuesto."""


class ValidadorContrasena:
    ESPECIALES = "!@#$%^&*()-_=+[]{};:,.<>/?¿¡|~"

    @classmethod
    def validar(cls, contrasena: str, confirmacion: str) -> None:
        if len(contrasena) < 8:
            raise ContrasenaInvalida("La contraseña debe tener mínimo 8 caracteres.")
        if " " in contrasena:
            raise ContrasenaInvalida("La contraseña no debe tener espacios en blanco.")
        if not any(c.islower() for c in contrasena):
            raise ContrasenaInvalida("Debe tener por lo menos una letra minúscula.")
        if not any(c.isupper() for c in contrasena):
            raise ContrasenaInvalida("Debe tener por lo menos una letra mayúscula.")
        if not any(c.isdigit() for c in contrasena):
            raise ContrasenaInvalida("Debe tener por lo menos un número.")
        if not any(c in cls.ESPECIALES for c in contrasena):
            raise ContrasenaInvalida("Debe tener por lo menos un carácter especial.")
        if contrasena != confirmacion:
            raise ContrasenaInvalida("Las dos contraseñas no son iguales.")


class VentanaMaraton:
    def __init__(self, raiz: tk.Tk):
        self.raiz = raiz
        self.equipo = None
        raiz.title("Maratón de programación")
        raiz.resizable(False, False)
        pestanas = ttk.Notebook(raiz)
        pestanas.pack(padx=10, pady=10)

        p1 = tk.Frame(pestanas, padx=12, pady=10)
        pestanas.add(p1, text="Equipo")
        datos = tk.LabelFrame(p1, text=" Datos del equipo ", padx=8, pady=6)
        datos.grid(row=0, column=0, sticky="ew")
        self.campos_equipo = {}
        for i, etiqueta in enumerate(["Nombre del equipo", "Universidad", "Lenguaje"]):
            tk.Label(datos, text=f"{etiqueta}:").grid(row=i, column=0, sticky="w", pady=2)
            e = tk.Entry(datos, width=24)
            e.grid(row=i, column=1, pady=2)
            self.campos_equipo[etiqueta] = e
        tk.Button(datos, text="Crear equipo", command=self.crear_equipo).grid(row=3, column=0, columnspan=2, pady=5)

        integ = tk.LabelFrame(p1, text=" Integrantes ", padx=8, pady=6)
        integ.grid(row=1, column=0, sticky="ew", pady=8)
        tk.Label(integ, text="Nombre:").grid(row=0, column=0, sticky="w")
        self.nombre_prog = tk.Entry(integ, width=24)
        self.nombre_prog.grid(row=0, column=1, pady=2)
        tk.Label(integ, text="Apellidos:").grid(row=1, column=0, sticky="w")
        self.apellidos_prog = tk.Entry(integ, width=24)
        self.apellidos_prog.grid(row=1, column=1, pady=2)
        tk.Button(integ, text="Añadir programador", command=self.anadir).grid(row=2, column=0, columnspan=2, pady=5)
        self.lista = tk.Listbox(integ, height=3, width=38)
        self.lista.grid(row=3, column=0, columnspan=2)
        self.estado = tk.Label(p1, text="Cree un equipo para empezar.", fg="#555")
        self.estado.grid(row=2, column=0, sticky="w")

        p2 = tk.Frame(pestanas, padx=12, pady=10)
        pestanas.add(p2, text="Contraseña")
        tk.Label(p2, text="Contraseña:").grid(row=0, column=0, sticky="w", pady=4)
        self.clave1 = tk.Entry(p2, show="*", width=24)
        self.clave1.grid(row=0, column=1)
        tk.Label(p2, text="Confirmar:").grid(row=1, column=0, sticky="w", pady=4)
        self.clave2 = tk.Entry(p2, show="*", width=24)
        self.clave2.grid(row=1, column=1)
        tk.Button(p2, text="Validar contraseña", command=self.validar_contrasena) \
            .grid(row=2, column=0, columnspan=2, pady=8)
        self.estado_clave = tk.Label(p2, text="")
        self.estado_clave.grid(row=3, column=0, columnspan=2)

    def crear_equipo(self):
        valores = [e.get().strip() for e in self.campos_equipo.values()]
        if not all(valores):
            messagebox.showwarning("Campos obligatorios", "Ingrese todos los datos del equipo.")
            return
        self.equipo = EquipoMaratonProgramacion(*valores)
        self.lista.delete(0, tk.END)
        self.estado.config(text=f"Equipo '{valores[0]}' creado (0/3 integrantes).", fg="#1f3b63")

    def anadir(self):
        if self.equipo is None:
            messagebox.showwarning("Sin equipo", "Primero cree el equipo.")
            return
        nombre, apellidos = self.nombre_prog.get().strip(), self.apellidos_prog.get().strip()
        try:
            EquipoMaratonProgramacion.validar_campo(nombre)
            EquipoMaratonProgramacion.validar_campo(apellidos)
            self.equipo.anadir(Programador(nombre, apellidos))
        except ValueError as e:
            messagebox.showerror("Excepción de validación", str(e))
            return
        except OverflowError as e:
            messagebox.showerror("Equipo lleno", str(e))
            return
        self.lista.insert(tk.END, f"{nombre} {apellidos}")
        self.nombre_prog.delete(0, tk.END)
        self.apellidos_prog.delete(0, tk.END)
        completo = "completo" if self.equipo.esta_completo() else "incompleto (mínimo 2)"
        self.estado.config(text=f"{self.equipo.tamano_equipo}/3 integrantes — equipo {completo}.")

    def validar_contrasena(self):
        try:
            ValidadorContrasena.validar(self.clave1.get(), self.clave2.get())
        except ContrasenaInvalida as e:
            self.estado_clave.config(text="Contraseña inválida", fg="#c62828")
            messagebox.showerror("Contraseña inválida", str(e))
            return
        self.estado_clave.config(text="✔ Contraseña válida", fg="#2e7d32")


def main():
    raiz = tk.Tk()
    VentanaMaraton(raiz)
    raiz.mainloop()


if __name__ == "__main__":
    main()
