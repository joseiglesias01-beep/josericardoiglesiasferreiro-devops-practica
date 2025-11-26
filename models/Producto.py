import uuid

class Producto:
    """Representa un producto genérico en la tienda."""
    def __init__(self, nombre: str, precio: float, stock: int):
        """
        Inicializa un producto.
        Args:
            nombre (str): Nombre del producto.
            precio (float): Precio del producto.
            stock (int): Cantidad disponible en stock.
        """
        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")
        if stock < 0:
            raise ValueError("El stock no puede ser negativo.")
        self.id = str(uuid.uuid4())
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def hay_stock(self, cantidad: int):
        """Verifica si hay suficiente stock para la cantidad solicitada."""
        return cantidad > 0 and self.stock >= cantidad

    def actualizar_stock(self, cantidad: int):
        """Actualiza el stock del producto sumando la cantidad indicada."""
        nuevo_stock = self.stock + cantidad
        if nuevo_stock < 0:
            raise ValueError("Stock insuficiente.")
        self.stock = nuevo_stock

    def __str__(self):
        """Devuelve una representación en texto del producto."""
        return f"Producto(id={self.id}, nombre={self.nombre}, precio={self.precio}€, stock={self.stock})"


class ProductoElectronico(Producto):
    """Representa un producto electrónico con garantía."""
    def __init__(self, nombre: str, precio: float, stock: int, garantia_meses: int = 24):
        """
        Inicializa un producto electrónico.
        Args:
            nombre (str): Nombre del producto.
            precio (float): Precio del producto.
            stock (int): Cantidad disponible en stock.
            garantia_meses (int): Meses de garantía.
        """
        super().__init__(nombre, precio, stock)
        if garantia_meses <= 0:
            raise ValueError("Garantía inválida.")
        self.garantia_meses = garantia_meses

    def __str__(self):
        """Devuelve una representación en texto del producto electrónico."""
        return f"ProductoElectronico(id={self.id}, nombre={self.nombre}, precio={self.precio}€, stock={self.stock}, garantia={self.garantia_meses}m)"


class ProductoRopa(Producto):
    """Representa un producto de ropa con talla y color."""
    def __init__(self, nombre: str, precio: float, stock: int, talla: str, color: str):
        """
        Inicializa un producto de ropa.
        Args:
            nombre (str): Nombre del producto.
            precio (float): Precio del producto.
            stock (int): Cantidad disponible en stock.
            talla (str): Talla de la prenda.
            color (str): Color de la prenda.
        """
        super().__init__(nombre, precio, stock)
        if not talla or not color:
            raise ValueError("Talla y color obligatorios.")
        self.talla = talla
        self.color = color

    def __str__(self):
        """Devuelve una representación en texto del producto de ropa."""
        return f"ProductoRopa(id={self.id}, nombre={self.nombre}, precio={self.precio}€, stock={self.stock}, talla={self.talla}, color={self.color})"
