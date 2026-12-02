# Universidad Nacional de Colombia - Sede Medellín

## Programación Orientada a Objetos 2026-2S

### Actividad 4 (individual, 20%)

- **Estudiante:** Emmanuel Giraldo Monsalve
- **Docente:** Walter Hugo Arboleda Mazo

Ejercicios 6.4 a 6.8 (excepciones, validación de campos y lectura de archivos) del libro *Ejercicios de programación orientada a objetos con Java y UML* (Leonardo Bermón Angarita), hechos en Python con interfaz gráfica Tkinter e incluyendo la parte propuesta.

| Archivo | Ejercicio | Clases |
|---|---|---|
| `ejercicio_6_4_excepciones.py` | Ejercicio 6.4 — Excepciones (pág. 400) | `VentanaExcepciones`, `PruebaExcepciones` |
| `ejercicio_6_5_vendedor.py` | Ejercicio 6.5 — Lanzamiento de excepciones (pág. 406) | `VentanaVendedor`, `Vendedor`, `TablaASCII` |
| `ejercicio_6_6_calculos.py` | Ejercicio 6.6 — Múltiples except (pág. 412) | `VentanaCalculos`, `CalculosNumericos` |
| `ejercicio_6_7_maraton.py` | Ejercicio 6.7 — Validación de campos (pág. 418) | `VentanaMaraton`, `EquipoMaratonProgramacion`, `Programador`, `ValidadorContrasena`, `ContrasenaInvalida`, `Exception` |
| `ejercicio_6_8_leer_archivo.py` | Ejercicio 6.8 — Lectura de archivos (pág. 427) | `VentanaLeerArchivo`, `LeerArchivo` |

## Cómo ejecutar

```bash
python ejercicio_6_4_excepciones.py
```

El archivo `prueba.txt` sirve para probar el ejercicio 6.8.

## Interfaz de usuario

![Salida de los cuatro bloques try](capturas/6_4_todos.png)
![Vendedor registrado](capturas/6_5_registro.png)
![Logaritmo neperiano](capturas/6_6_logaritmo.png)
![Equipo con dos integrantes](capturas/6_7_equipo.png)
![Contenido de prueba.txt](capturas/6_8_lectura.png)

## Diagramas

### Ejercicio 6.4 — Excepciones (pág. 400)

```mermaid
classDiagram
    class VentanaExcepciones {
        + PRUEBAS: list
        - raiz: Tk
        - consola: ScrolledText
        + ejecutar(titulo, prueba): None
        + ejecutar_todos(): None
    }
    class PruebaExcepciones {
        + division_por_cero(): list$
        + objeto_nulo(): list$
        + indice_fuera_de_limite(): list$
        + formato_numero(): list$
    }
    VentanaExcepciones ..> PruebaExcepciones : usa
```

![Casos de uso](diagramas/casos_uso_ejercicio_6_4_excepciones.png)

### Ejercicio 6.5 — Lanzamiento de excepciones (pág. 406)

```mermaid
classDiagram
    class VentanaVendedor {
        - tabla: TablaASCII
        - campos: dict[str, Entry]
        + registrar(): None
        + consultar(): None
        + asignar(): None
    }
    class Vendedor {
        - nombre: str
        - apellidos: str
        - edad: int
        +Vendedor(nombre, apellidos)
        + verificar_edad(edad: int): None
        + imprimir(): str
    }
    class TablaASCII {
        - tabla: dict[str, int]
        + get(simbolo: str): int
        + set(simbolo: str, numero: int): None
    }
    VentanaVendedor ..> Vendedor : crea
    VentanaVendedor --> TablaASCII : 1
```

![Casos de uso](diagramas/casos_uso_ejercicio_6_5_vendedor.png)

### Ejercicio 6.6 — Múltiples except (pág. 412)

```mermaid
classDiagram
    class VentanaCalculos {
        - pestanas: Notebook
        - entradas: dict
        - salidas: dict
        - _ejecutar(pestana, calculo, tipo): None
        + logaritmo()
        + raiz_cuadrada()
        + pendiente()
        + punto_medio()
        + raices()
        + base()
    }
    class CalculosNumericos {
        + calcular_logaritmo_neperiano(valor): float$
        + calcular_raiz_cuadrada(valor): float$
        + calcular_pendiente(x1, y1, x2, y2): float$
        + calcular_punto_medio(x1, y1, x2, y2): tuple$
        + calcular_raices(a, b, c): tuple$
        + convertir_base(numero, base): str$
    }
    VentanaCalculos ..> CalculosNumericos : usa
```

![Casos de uso](diagramas/casos_uso_ejercicio_6_6_calculos.png)

### Ejercicio 6.7 — Validación de campos (pág. 418)

```mermaid
classDiagram
    class VentanaMaraton {
        - equipo: EquipoMaratonProgramacion
        - campos_equipo: dict
        - lista: Listbox
        + crear_equipo(): None
        + anadir(): None
        + validar_contrasena(): None
    }
    class EquipoMaratonProgramacion {
        + MAXIMO: int = 3
        + MINIMO: int = 2
        - nombre_equipo: str
        - universidad: str
        - lenguaje_programacion: str
        - tamano_equipo: int
        + esta_lleno(): bool
        + esta_completo(): bool
        + anadir(programador): None
        + validar_campo(campo: str): None$
    }
    class Programador {
        - nombre: str
        - apellidos: str
    }
    class ValidadorContrasena {
        + ESPECIALES: str
        + validar(contrasena, confirmacion): None  {class}
    }
    class ContrasenaInvalida {
    }
    class Exception {
    }
    VentanaMaraton --> EquipoMaratonProgramacion : 1
    EquipoMaratonProgramacion --> Programador : programadores 2..3
    VentanaMaraton ..> ValidadorContrasena : usa
    ValidadorContrasena ..> ContrasenaInvalida : lanza
    Exception <|-- ContrasenaInvalida
```

![Casos de uso](diagramas/casos_uso_ejercicio_6_7_maraton.png)

### Ejercicio 6.8 — Lectura de archivos (pág. 427)

```mermaid
classDiagram
    class VentanaLeerArchivo {
        - ruta: Entry
        - texto: ScrolledText
        + examinar(): None
        + mostrar(mayusculas: bool): None
    }
    class LeerArchivo {
        - nombre_archivo: str
        + leer_lineas(): list[str]
        + leer_mayusculas(): list[str]
    }
    VentanaLeerArchivo ..> LeerArchivo : crea
```

![Casos de uso](diagramas/casos_uso_ejercicio_6_8_leer_archivo.png)

