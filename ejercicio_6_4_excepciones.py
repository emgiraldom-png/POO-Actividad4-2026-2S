"""
Ejercicio 6.4 - Excepciones (Bermón, pág. 400) con interfaz gráfica.
Muestra en una ventana qué se imprime al ejecutar bloques try / except / finally:
1) una división por cero y 2) un llamado sobre un objeto nulo (None).

Ejercicio propuesto (pág. 405), también ejecutable desde la ventana:
3) acceder a un índice por fuera del límite de un texto.
4) convertir a número un texto que no es numérico.

Autor: Emmanuel Giraldo Monsalve
"""
import tkinter as tk
from tkinter import scrolledtext


class PruebaExcepciones:
    """Cada método ejecuta un bloque try y devuelve las líneas que se 'imprimen'."""

    @staticmethod
    def division_por_cero() -> list:
        salida = []
        try:
            salida.append("Ingresando al primer try")
            cociente = 10000 / 0  # se lanza ZeroDivisionError
            salida.append("Después de la división")  # nunca se ejecuta
        except ZeroDivisionError:
            salida.append("División por cero")
        finally:
            salida.append("Ingresando al primer finally")
        return salida

    @staticmethod
    def objeto_nulo() -> list:
        salida = []
        try:
            salida.append("Ingresando al segundo try")
            objeto = None
            objeto.upper()  # se lanza AttributeError
            salida.append("Imprimiendo objeto")
        except ZeroDivisionError:
            salida.append("División por cero")  # no corresponde a este error
        except Exception:
            salida.append("Ocurrió una excepción")
        finally:
            salida.append("Ingresando al segundo finally")
        return salida

    # ---- Ejercicios propuestos ----
    @staticmethod
    def indice_fuera_de_limite() -> list:
        salida = []
        try:
            texto = "Programación"
            caracter = texto[14]  # el texto solo tiene 12 caracteres
            salida.append(caracter)
        except IndexError:
            salida.append("Índice de string por fuera del límite")
        return salida

    @staticmethod
    def formato_numero() -> list:
        salida = []
        try:
            numero = int("Número")
            salida.append(str(numero))
        except ValueError:
            salida.append("Excepción de formato de número")
        finally:
            salida.append("Ingresando al finally")
        return salida


class VentanaExcepciones:
    PRUEBAS = [
        ("1. División por cero", PruebaExcepciones.division_por_cero),
        ("2. Objeto nulo", PruebaExcepciones.objeto_nulo),
        ("3. Índice fuera de límite", PruebaExcepciones.indice_fuera_de_limite),
        ("4. Formato de número", PruebaExcepciones.formato_numero),
    ]

    def __init__(self, raiz: tk.Tk):
        self.raiz = raiz
        raiz.title("Prueba de excepciones")
        raiz.resizable(False, False)
        tk.Label(raiz, text="Ejecute un bloque try / except / finally",
                 font=("Arial", 11, "bold")).grid(row=0, column=0, columnspan=2, pady=(12, 6))
        for i, (texto, prueba) in enumerate(self.PRUEBAS):
            tk.Button(raiz, text=texto, width=24, command=lambda t=texto, p=prueba: self.ejecutar(t, p)) \
                .grid(row=1 + i // 2, column=i % 2, padx=8, pady=4)
        tk.Button(raiz, text="Ejecutar todos", bg="#1f3b63", fg="white", command=self.ejecutar_todos) \
            .grid(row=3, column=0, columnspan=2, pady=6)
        self.consola = scrolledtext.ScrolledText(raiz, width=52, height=24, font=("Courier", 10),
                                                 bg="#111", fg="#9fe870")
        self.consola.grid(row=4, column=0, columnspan=2, padx=10, pady=(4, 12))

    def ejecutar(self, titulo, prueba):
        self.consola.insert(tk.END, f">>> {titulo}\n")
        for linea in prueba():
            self.consola.insert(tk.END, f"{linea}\n")
        self.consola.insert(tk.END, "\n")
        self.consola.see(tk.END)

    def ejecutar_todos(self):
        self.consola.delete("1.0", tk.END)
        for titulo, prueba in self.PRUEBAS:
            self.ejecutar(titulo, prueba)


def main():
    raiz = tk.Tk()
    VentanaExcepciones(raiz)
    raiz.mainloop()


if __name__ == "__main__":
    main()
