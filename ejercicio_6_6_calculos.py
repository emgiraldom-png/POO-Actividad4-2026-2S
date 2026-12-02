"""
Ejercicio 6.6 - Múltiples except (Bermón, pág. 412) con interfaz gráfica.
Clase CalculosNumericos con métodos estáticos para el logaritmo neperiano y la
raíz cuadrada; si el valor no es positivo se lanza una excepción aritmética.

Ejercicio propuesto (pág. 417): agregar, con sus manejadores de excepciones,
- la pendiente de una recta,
- el punto medio de una recta,
- las raíces de una ecuación cuadrática,
- la conversión de un número en base 10 a base b.

Autor: Emmanuel Giraldo Monsalve
"""
import math
import tkinter as tk
from tkinter import messagebox, ttk


class CalculosNumericos:
    @staticmethod
    def calcular_logaritmo_neperiano(valor: float) -> float:
        if valor <= 0:
            raise ArithmeticError("El valor debe ser un número positivo para calcular el logaritmo.")
        return math.log(valor)

    @staticmethod
    def calcular_raiz_cuadrada(valor: float) -> float:
        if valor < 0:
            raise ArithmeticError("El valor debe ser un número positivo para calcular la raíz cuadrada.")
        return math.sqrt(valor)

    # ---- Ejercicio propuesto ----
    @staticmethod
    def calcular_pendiente(x1, y1, x2, y2) -> float:
        if x2 == x1:
            raise ZeroDivisionError("La recta es vertical: la pendiente no está definida.")
        return (y2 - y1) / (x2 - x1)

    @staticmethod
    def calcular_punto_medio(x1, y1, x2, y2) -> tuple:
        return (x1 + x2) / 2, (y1 + y2) / 2

    @staticmethod
    def calcular_raices(a, b, c) -> tuple:
        if a == 0:
            raise ZeroDivisionError("El coeficiente a no puede ser cero.")
        discriminante = b ** 2 - 4 * a * c
        if discriminante < 0:
            raise ArithmeticError("La ecuación no tiene raíces reales (discriminante negativo).")
        raiz = math.sqrt(discriminante)
        return (-b + raiz) / (2 * a), (-b - raiz) / (2 * a)

    @staticmethod
    def convertir_base(numero: int, base: int) -> str:
        if not 2 <= base <= 16:
            raise ValueError("La base debe estar entre 2 y 16.")
        if numero < 0:
            raise ValueError("El número debe ser positivo.")
        digitos = "0123456789ABCDEF"
        if numero == 0:
            return "0"
        resultado = ""
        while numero > 0:
            resultado = digitos[numero % base] + resultado
            numero //= base
        return resultado


class VentanaCalculos:
    def __init__(self, raiz: tk.Tk):
        self.raiz = raiz
        raiz.title("Cálculos numéricos")
        raiz.resizable(False, False)
        self.pestanas = ttk.Notebook(raiz)
        self.pestanas.pack(padx=10, pady=10)
        self.entradas = {}
        self.salidas = {}
        self._pestana("Logaritmo y raíz", ["Valor"],
                      [("Logaritmo neperiano", self.logaritmo), ("Raíz cuadrada", self.raiz_cuadrada)])
        self._pestana("Recta", ["x1", "y1", "x2", "y2"],
                      [("Pendiente", self.pendiente), ("Punto medio", self.punto_medio)])
        self._pestana("Ecuación cuadrática", ["a", "b", "c"], [("Calcular raíces", self.raices)])
        self._pestana("Cambio de base", ["Número (base 10)", "Base b"], [("Convertir", self.base)])

    def _pestana(self, nombre, campos, botones):
        marco = tk.Frame(self.pestanas, padx=12, pady=10)
        self.pestanas.add(marco, text=nombre)
        self.entradas[nombre] = []
        for i, campo in enumerate(campos):
            tk.Label(marco, text=f"{campo}:").grid(row=i, column=0, sticky="w", pady=3)
            e = tk.Entry(marco, width=14)
            e.grid(row=i, column=1, pady=3, sticky="w")
            self.entradas[nombre].append(e)
        fila_botones = tk.Frame(marco)
        fila_botones.grid(row=len(campos), column=0, columnspan=2, pady=8)
        for texto, accion in botones:
            tk.Button(fila_botones, text=texto, command=accion).pack(side="left", padx=4)
        self.salidas[nombre] = tk.Label(marco, text="Resultado:", font=("Arial", 10, "bold"))
        self.salidas[nombre].grid(row=len(campos) + 1, column=0, columnspan=2, sticky="w")

    def _leer(self, pestana, tipo=float):
        return [tipo(e.get()) for e in self.entradas[pestana]]

    def _ejecutar(self, pestana, calculo, tipo=float):
        """Bloque try con varios except (tema del ejercicio)."""
        try:
            valores = self._leer(pestana, tipo)
            texto = calculo(*valores)
            self.salidas[pestana].config(text=f"Resultado: {texto}")
        except ValueError as e:
            mensaje = str(e) if "could not convert" not in str(e) and "invalid literal" not in str(e) \
                else "Los valores deben ser numéricos."
            messagebox.showerror("Excepción de entrada incorrecta", mensaje)
        except ZeroDivisionError as e:
            messagebox.showerror("Excepción: división por cero", str(e))
        except ArithmeticError as e:
            messagebox.showerror("Excepción aritmética", str(e))

    def logaritmo(self):
        self._ejecutar("Logaritmo y raíz", lambda v: f"{CalculosNumericos.calcular_logaritmo_neperiano(v):.6f}")

    def raiz_cuadrada(self):
        self._ejecutar("Logaritmo y raíz", lambda v: f"{CalculosNumericos.calcular_raiz_cuadrada(v):.6f}")

    def pendiente(self):
        self._ejecutar("Recta", lambda *p: f"m = {CalculosNumericos.calcular_pendiente(*p):.4f}")

    def punto_medio(self):
        self._ejecutar("Recta", lambda *p: "({:.2f}, {:.2f})".format(*CalculosNumericos.calcular_punto_medio(*p)))

    def raices(self):
        self._ejecutar("Ecuación cuadrática",
                       lambda *c: "x1 = {:.4f}, x2 = {:.4f}".format(*CalculosNumericos.calcular_raices(*c)))

    def base(self):
        self._ejecutar("Cambio de base", lambda n, b: CalculosNumericos.convertir_base(n, b), tipo=int)


def main():
    raiz = tk.Tk()
    VentanaCalculos(raiz)
    raiz.mainloop()


if __name__ == "__main__":
    main()
