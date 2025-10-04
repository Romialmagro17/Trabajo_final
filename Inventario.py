# Archivo: Inventario.py
# Gestión de la colección de productos y la persistencia de datos (CSV).

from Producto import Producto
import csv
import os  # Necesario para verificar si el archivo existe


class Inventario:
    def __init__(self, archivo_datos="inventario.csv"):
        self.productos = []  # Colección: Lista de objetos Producto [cite: 43]
        self.archivo_datos = archivo_datos
        self.cargar_inventario()  # Carga los datos al iniciar

    # ===============================================
    # PERSISTENCIA DE DATOS (CSV) - Parte clave
    # ===============================================

    def cargar_inventario(self):
        """Carga los productos desde el archivo CSV."""
        self.productos = []  # Limpia la lista antes de cargar
        if not os.path.exists(self.archivo_datos):
            print("Archivo de inventario no encontrado. Iniciando inventario vacío.")
            return

        try:
            with open(self.archivo_datos, mode='r', newline='') as file:
                reader = csv.reader(file)
                for row in reader:
                    if len(row) == 4:
                        # Convertir tipos de datos
                        producto = Producto(row[0], row[1], int(row[2]), float(row[3]))
                        self.productos.append(producto)
        except Exception as e:
            print(f"Error al cargar el inventario: {e}")

    def guardar_inventario(self):
        """Guarda la lista actual de productos en el archivo CSV."""
        try:
            with open(self.archivo_datos, mode='w', newline='') as file:
                writer = csv.writer(file)
                for producto in self.productos:
                    # Escribe los atributos del producto en el archivo
                    writer.writerow([
                        producto.get_id(),
                        producto.get_nombre(),
                        producto.get_cantidad(),
                        producto.get_precio()
                    ])
        except Exception as e:
            print(f"Error al guardar el inventario: {e}")

    # ===============================================
    # OPERACIONES CRUD
    # ===============================================

    # Método para agregar producto (ya implementado previamente)
    def agregar_producto(self, producto):
        """Añade un objeto Producto a la lista y guarda[cite: 45]."""
        self.productos.append(producto)
        self.guardar_inventario()

    def modificar_producto(self, id, nuevo_nombre, nueva_cant, nuevo_precio):
        """Busca y modifica un producto por ID[cite: 47]."""
        for producto in self.productos:
            if producto.get_id() == id:
                producto.set_nombre(nuevo_nombre)
                producto.set_cantidad(nueva_cant)
                producto.set_precio(nuevo_precio)
                self.guardar_inventario()  # Guarda los cambios
                return True
        return False

    # MÉTODO CLAVE PARA LA ELIMINACIÓN
    def eliminar_producto(self, id):
        """Busca y elimina un producto por ID de la lista[cite: 46]."""
        producto_encontrado = None
        for producto in self.productos:
            if producto.get_id() == id:
                producto_encontrado = producto
                break

        if producto_encontrado:
            # Elimina el objeto de la colección (lista)
            self.productos.remove(producto_encontrado)
            # Guarda los cambios en el archivo CSV para que sean permanentes
            self.guardar_inventario()
            return True

        return False

# FIN de la clase Inventario