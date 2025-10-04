# Archivo: Producto.py
# Descripción: Define la clase Producto con sus atributos (ID, nombre, cantidad, precio)
# y métodos para encapsulamiento (getters y setters).

class Producto:
    # 1. Constructor (__init__)
    def __init__(self, id, nombre, cantidad, precio):
        """Inicializa un nuevo objeto Producto con sus atributos."""
        self._id = id
        self._nombre = nombre  # Atributo privado para el nombre
        self._cantidad = cantidad  # Atributo privado para la cantidad
        self._precio = precio  # Atributo privado para el precio

    # ===============================================
    # 2. MÉTODOS GETTERS (Acceso de lectura a los datos)
    # ===============================================

    def get_id(self):
        """Retorna el ID del producto."""
        return self._id

    def get_nombre(self):
        """Retorna el nombre del producto."""
        return self._nombre

    def get_cantidad(self):
        """Retorna la cantidad actual del producto."""
        return self._cantidad

    def get_precio(self):
        """Retorna el precio del producto."""
        return self._precio

    # ===============================================
    # 3. MÉTODOS SETTERS (Acceso de escritura/modificación a los datos)
    # ===============================================

    def set_nombre(self, nuevo_nombre):
        """Modifica el nombre del producto."""
        self._nombre = nuevo_nombre

    def set_cantidad(self, nueva_cantidad):
        """Modifica la cantidad del producto."""
        # Se puede agregar validación aquí (ej: if nueva_cantidad >= 0:)
        self._cantidad = nueva_cantidad

    def set_precio(self, nuevo_precio):
        """Modifica el precio del producto."""
        # Se puede agregar validación aquí (ej: if nuevo_precio > 0:)
        self._precio = nuevo_precio

    # 4. Representación del Producto (Útil para debug y listados)
    def __str__(self):
        """Retorna una representación legible del objeto Producto."""
        return f"ID: {self._id} | Nombre: {self._nombre} | Cantidad: {self._cantidad} | Precio: ${self._precio:.2f}"

# FIN de la clase Producto