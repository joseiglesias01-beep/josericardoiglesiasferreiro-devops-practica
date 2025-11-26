import uuid
from datetime import datetime

class PedidoItem:
    """Representa un ítem dentro de un pedido."""
    def __init__(self, producto_id: str, nombre: str, precio_unitario: float, cantidad: int):
        """
        Inicializa un PedidoItem.
        Args:
            producto_id (str): ID del producto.
            nombre (str): Nombre del producto.
            precio_unitario (float): Precio unitario del producto.
            cantidad (int): Cantidad solicitada.
        """
        if cantidad <= 0:
            raise ValueError("Cantidad inválida")
        if precio_unitario < 0:
            raise ValueError("Precio inválido")
        self.producto_id = producto_id
        self.nombre = nombre
        self.precio_unitario = precio_unitario
        self.cantidad = cantidad

    def subtotal(self):
        """Calcula el subtotal del ítem."""
        return self.precio_unitario * self.cantidad


class Pedido:
    """Representa un pedido realizado por un cliente."""
    def __init__(self, cliente_id: str, items: list, cliente_nombre: str = None):
        """
        Inicializa un Pedido.
        Args:
            cliente_id (str): ID del cliente.
            items (list): Lista de PedidoItem.
            cliente_nombre (str, opcional): Nombre del cliente.
        """
        if not items:
            raise ValueError("El pedido debe tener productos")
        self.id = str(uuid.uuid4())
        self.cliente_id = cliente_id
        self.cliente_nombre = cliente_nombre or f"Cliente({cliente_id})"
        self.items = items
        self.fecha = datetime.now()

    def total(self):
        """Calcula el total del pedido."""
        return round(sum(i.subtotal() for i in self.items), 2)

    def __str__(self):
        """Devuelve una representación en texto del pedido."""
        lineas = "\n".join([f"  - {i.nombre} x{i.cantidad} @ {i.precio_unitario}€ = {i.subtotal()}€" for i in self.items])
        return f"Pedido(id={self.id}, fecha={self.fecha}, cliente={self.cliente_nombre})\n{lineas}\nTotal: {self.total()}€"
