# Archivo: main.py
# Descripción: Archivo principal que ejecuta la Interfaz Gráfica (GUI) utilizando Tkinter.
# Implementa la pantalla de inicio, el menú y el formulario de gestión de productos.

import tkinter as tk
from tkinter import ttk, messagebox  # Importamos ttk para Treeview y messagebox para alertas
from Inventario import Inventario  # Importamos la clase Inventario
from Producto import Producto  # Importamos la clase Producto


# =========================================================================
# CLASE PRINCIPAL DE LA APLICACIÓN (GUI)
# =========================================================================

class AppInventario(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Gestión de Inventario - POO UEA")
        self.geometry("600x400")

        # 1. Inicialización del modelo de datos
        self.inventario = Inventario()

        # 2. Implementación de Atajo de Teclado: Cerrar con Escape
        self.bind('<Escape>', lambda e: self.quit())

        # Contenedor principal para las vistas
        self.main_frame = tk.Frame(self)
        self.main_frame.pack(fill="both", expand=True)

        self.crear_menu()
        self.mostrar_pantalla_principal()

    # ---------------------------------------------------------------------
    # ESTRUCTURA Y MENÚ
    # ---------------------------------------------------------------------

    def crear_menu(self):
        """Crea la barra de menú con las opciones requeridas (Productos y Salir)."""
        menu_bar = tk.Menu(self)
        self.config(menu=menu_bar)

        opciones_menu = tk.Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="Opciones", menu=opciones_menu)

        opciones_menu.add_command(label="Productos", command=self.abrir_formulario_productos)
        opciones_menu.add_separator()
        opciones_menu.add_command(label="Salir", command=self.quit)

    def mostrar_pantalla_principal(self):
        """Muestra la pantalla inicial con la información del estudiante."""

        # Limpia el frame principal para mostrar el contenido
        for widget in self.main_frame.winfo_children():
            widget.destroy()

        label_titulo = tk.Label(self.main_frame, text="UNIVERSIDAD ESTATAL AMAZÓNICA", font=("Arial", 16, "bold"))
        label_titulo.pack(pady=(50, 10))

        label_tarea = tk.Label(self.main_frame, text="Programación Orientada a Objetos: Sistema de Inventario",
                               font=("Arial", 12))
        label_tarea.pack(pady=5)

        label_estudiante = tk.Label(self.main_frame, text="Estudiante: Génesis Romina Almagro Villegas",
                                    font=("Arial", 10))
        label_estudiante.pack(pady=5)

        label_instruccion = tk.Label(self.main_frame, text="Utilice el menú 'Opciones' -> 'Productos' para comenzar.",
                                     font=("Arial", 10, "italic"))
        label_instruccion.pack(pady=20)

    # ---------------------------------------------------------------------
    # FORMULARIO DE GESTIÓN DE PRODUCTOS
    # ---------------------------------------------------------------------

    def abrir_formulario_productos(self):
        """Abre la nueva ventana (Toplevel) para la gestión de productos."""

        formulario = tk.Toplevel(self)
        formulario.title("Gestión de Productos")
        formulario.geometry("850x550")
        formulario.transient(self)  # Mantiene la ventana principal visible

        # Frame superior para entradas de datos
        input_frame = tk.LabelFrame(formulario, text="Datos del Producto")
        input_frame.pack(padx=10, pady=10, fill="x")

        # Variables de control para las entradas
        self.entry_id = tk.StringVar()
        self.entry_nombre = tk.StringVar()
        self.entry_cantidad = tk.StringVar()
        self.entry_precio = tk.StringVar()

        # Creación de campos de entrada (Labels y Entry)
        fields = [
            ("ID:", self.entry_id),
            ("Nombre:", self.entry_nombre),
            ("Cantidad:", self.entry_cantidad),
            ("Precio:", self.entry_precio)
        ]

        for i, (text, var) in enumerate(fields):
            tk.Label(input_frame, text=text).grid(row=0, column=i * 2, padx=5, pady=5)
            tk.Entry(input_frame, textvariable=var, width=15).grid(row=0, column=i * 2 + 1, padx=5, pady=5)

        # Frame para botones de acción
        btn_frame = tk.Frame(formulario)
        btn_frame.pack(pady=5)

        tk.Button(btn_frame, text="Ingresar", command=self.agregar_producto_gui).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Modificar", command=self.modificar_producto_gui).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Eliminar", command=self.eliminar_producto_seleccionado).pack(side=tk.LEFT, padx=5)

        # -----------------------------------------------------
        # TreeView (Listado de Productos)
        # -----------------------------------------------------

        list_frame = tk.Frame(formulario)
        list_frame.pack(padx=10, pady=10, fill="both", expand=True)

        columns = ("ID", "Nombre", "Cantidad", "Precio")
        self.tree = ttk.Treeview(list_frame, columns=columns, show='headings')

        # Configuración de las cabeceras (headings)
        self.tree.heading("ID", text="ID")
        self.tree.heading("Nombre", text="Nombre")
        self.tree.heading("Cantidad", text="Cantidad")
        self.tree.heading("Precio", text="Precio")

        # Definir el ancho de las columnas
        self.tree.column("ID", width=80, anchor=tk.CENTER)
        self.tree.column("Nombre", width=250)
        self.tree.column("Cantidad", width=100, anchor=tk.CENTER)
        self.tree.column("Precio", width=100, anchor=tk.E)

        # Scrollbar vertical
        vsb = ttk.Scrollbar(list_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=vsb.set)

        self.tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")

        # 3. Implementación de Atajo de Teclado: Eliminar con 'Delete'
        self.tree.bind('<Delete>', self.eliminar_producto_seleccionado)

        # Carga inicial de datos
        self.cargar_productos_en_treeview()

    def cargar_productos_en_treeview(self):
        """Limpia el TreeView y lo rellena con los datos del inventario (desde Inventario.py)."""

        # 1. Limpiar el contenido actual del TreeView
        for item in self.tree.get_children():
            self.tree.delete(item)

        # 2. Iterar sobre la colección de productos y agregar al TreeView
        for producto in self.inventario.productos:
            # La tupla de valores debe coincidir con las columnas definidas
            self.tree.insert("",
                             tk.END,
                             values=(producto.get_id(),
                                     producto.get_nombre(),
                                     producto.get_cantidad(),
                                     f"{producto.get_precio():.2f}"))  # Formato el precio a 2 decimales

    # ---------------------------------------------------------------------
    # MÉTODOS DE ACCIÓN (Llamadas al Inventario)
    # ---------------------------------------------------------------------

    def agregar_producto_gui(self):
        """Captura datos de las entradas y llama al método de Inventario."""
        try:
            # Captura y validación básica de los datos
            id = self.entry_id.get()
            nombre = self.entry_nombre.get()
            cantidad = int(self.entry_cantidad.get())
            precio = float(self.entry_precio.get())

            if not id or not nombre:
                messagebox.showerror("Error", "ID y Nombre son campos obligatorios.")
                return

            # Crea un nuevo objeto Producto
            nuevo_producto = Producto(id, nombre, cantidad, precio)

            # Llama al método de la clase Inventario
            self.inventario.agregar_producto(nuevo_producto)

            messagebox.showinfo("Éxito", "Producto agregado y guardado correctamente.")

            # Actualiza la lista en la GUI
            self.cargar_productos_en_treeview()

            # Limpia los campos de entrada
            self.entry_id.set("")
            self.entry_nombre.set("")
            self.entry_cantidad.set("")
            self.entry_precio.set("")

        except ValueError:
            messagebox.showerror("Error de entrada", "Cantidad y Precio deben ser números válidos.")
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error al agregar: {e}")

    def modificar_producto_gui(self):
        """Captura datos y llama al método de Inventario para modificar."""
        # Se requiere obtener el ID del producto a modificar.
        # Por simplicidad, se usará el ID ingresado en el campo.
        try:
            id_a_modificar = self.entry_id.get()
            if not id_a_modificar:
                messagebox.showerror("Error", "Debe ingresar el ID del producto a modificar.")
                return

            # Captura los nuevos valores
            nuevo_nombre = self.entry_nombre.get()
            nueva_cantidad = int(self.entry_cantidad.get())
            nuevo_precio = float(self.entry_precio.get())

            # Llama al método de la clase Inventario (asumiendo que está implementado)
            if self.inventario.modificar_producto(id_a_modificar, nuevo_nombre, nueva_cantidad, nuevo_precio):
                messagebox.showinfo("Éxito", f"Producto ID {id_a_modificar} modificado correctamente.")
                self.cargar_productos_en_treeview()
            else:
                messagebox.showerror("Error", f"No se encontró el producto con ID {id_a_modificar}.")

        except ValueError:
            messagebox.showerror("Error de entrada", "Asegúrese de que Cantidad y Precio sean números.")
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error al modificar: {e}")

    def eliminar_producto_seleccionado(self, event=None):
        """Función asignada al botón Eliminar y al atajo de teclado <Delete>."""

        # Obtener el ítem seleccionado en el TreeView
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Debe seleccionar un producto de la lista para eliminar.")
            return

        # El ítem seleccionado nos da el identificador de la fila
        item_id = seleccion[0]
        # Obtenemos los valores de esa fila (es una tupla: ID, Nombre, Cantidad, Precio)
        valores = self.tree.item(item_id, 'values')

        # El ID es el primer elemento de la tupla
        id_a_eliminar = valores[0]
        nombre_producto = valores[1]

        # Pide confirmación
        confirmar = messagebox.askyesno(
            "Confirmar Eliminación",
            f"¿Está seguro de que desea eliminar el producto '{nombre_producto}' (ID: {id_a_eliminar})?"
        )

        if confirmar:
            # Llama al método de la clase Inventario
            if self.inventario.eliminar_producto(id_a_eliminar):
                messagebox.showinfo("Éxito", f"Producto ID {id_a_eliminar} eliminado y guardado.")
                self.cargar_productos_en_treeview()  # Actualiza la GUI
            else:
                messagebox.showerror("Error", f"No se pudo eliminar el producto con ID {id_a_eliminar}.")


# =========================================================================
# PUNTO DE ENTRADA DE LA APLICACIÓN
# =========================================================================

if __name__ == "__main__":
    app = AppInventario()
    app.mainloop()

# FIN del código main.py