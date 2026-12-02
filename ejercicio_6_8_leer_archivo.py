"""
Ejercicio 6.8 - Lectura de archivos (Bermón, pág. 427) con interfaz gráfica.
Lee un archivo de texto línea por línea y muestra su contenido en pantalla;
si el archivo no se puede leer se captura la excepción (OSError).

Ejercicio propuesto (pág. 431):
- Leer por teclado (campo de texto) el nombre del archivo y mostrar su contenido.
- Mostrar el contenido con todas las letras minúsculas convertidas a mayúsculas.

Autor: Emmanuel Giraldo Monsalve
"""
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext


class LeerArchivo:
    def __init__(self, nombre_archivo: str):
        self.nombre_archivo = nombre_archivo

    def leer_lineas(self) -> list:
        """Lee el archivo línea por línea (equivalente a BufferedReader.readLine())."""
        lineas = []
        with open(self.nombre_archivo, "r", encoding="utf-8") as archivo:
            linea = archivo.readline()
            while linea:
                lineas.append(linea.rstrip("\n"))
                linea = archivo.readline()
        return lineas

    def leer_mayusculas(self) -> list:
        """Ejercicio propuesto: contenido convertido a mayúsculas."""
        return [linea.upper() for linea in self.leer_lineas()]


class VentanaLeerArchivo:
    def __init__(self, raiz: tk.Tk):
        self.raiz = raiz
        raiz.title("Lector de archivos de texto")
        raiz.resizable(False, False)
        fila = tk.Frame(raiz)
        fila.pack(padx=10, pady=(12, 4), fill="x")
        tk.Label(fila, text="Archivo:").pack(side="left")
        self.ruta = tk.Entry(fila, width=40)
        self.ruta.pack(side="left", padx=5)
        tk.Button(fila, text="Examinar...", command=self.examinar).pack(side="left")
        botones = tk.Frame(raiz)
        botones.pack(pady=4)
        tk.Button(botones, text="Leer archivo", width=16, command=lambda: self.mostrar(False)).pack(side="left", padx=4)
        tk.Button(botones, text="Leer en MAYÚSCULAS", width=20, command=lambda: self.mostrar(True)).pack(side="left", padx=4)
        self.texto = scrolledtext.ScrolledText(raiz, width=62, height=14, font=("Courier", 10))
        self.texto.pack(padx=10, pady=(4, 12))

    def examinar(self):
        ruta = filedialog.askopenfilename(filetypes=[("Archivos de texto", "*.txt"), ("Todos", "*.*")])
        if ruta:
            self.ruta.delete(0, tk.END)
            self.ruta.insert(0, ruta)

    def mostrar(self, mayusculas: bool):
        lector = LeerArchivo(self.ruta.get().strip())
        try:
            lineas = lector.leer_mayusculas() if mayusculas else lector.leer_lineas()
        except OSError:
            messagebox.showerror("Error de lectura", "No se pudo leer el archivo.")
            return
        self.texto.delete("1.0", tk.END)
        self.texto.insert(tk.END, "\n".join(lineas))


def main():
    raiz = tk.Tk()
    VentanaLeerArchivo(raiz)
    raiz.mainloop()


if __name__ == "__main__":
    main()
