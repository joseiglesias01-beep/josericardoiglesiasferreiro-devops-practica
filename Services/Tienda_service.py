from models.Producto import Producto, ProductoElectronico, ProductoRopa
from models.Usuario import Usuario, Cliente, Administrador
from models.Pedido import Pedido, PedidoItem

class TiendaService:
    """Servicio principal para gestionar usuarios, productos y pedidos de la tienda."""
    def __init__(self):
        """Inicializa el servicio de la tienda con estructuras vacías."""
        self.usuarios = {}
        self.productos = {}
        self.pedidos = {}
        self.email_index = {}

    def registrar_usuario(self, tipo: str, nombre: str, email: str, **kwargs):
        """
        Registra un usuario en la tienda.
        Args:
            tipo (str): Tipo de usuario ('cliente' o 'administrador').
            nombre (str): Nombre del usuario.
            email (str): Correo electrónico.
            **kwargs: Otros datos opcionales (ej. direccion_postal).
        Returns:
            Usuario creado.
        """
        if tipo == "cliente":
            usuario = Cliente(nombre, email, kwargs.get("direccion_postal", ""))
        elif tipo == "administrador":
            usuario = Administrador(nombre, email)
        else:
            raise ValueError("Tipo inválido")
        if email in self.email_index:
            raise ValueError("Email ya existe")
        self.usuarios[usuario.id] = usuario
        self.email_index[email] = usuario.id
        return usuario

    def agregar_producto(self, producto: Producto):
        """Agrega un producto a la tienda."""
        if producto.id in self.productos:
            raise ValueError("Producto ya existe")
        self.productos[producto.id] = producto
        return producto

    def eliminar_producto(self, producto_id: str):
        """Elimina un producto por su ID."""
        if producto_id not in self.productos:
            raise KeyError("Producto no encontrado")
        del self.productos[producto_id]

    def listar_productos(self):
        """Devuelve la lista de productos disponibles en la tienda."""
        return list(self.productos.values())

    def obtener_producto(self, producto_id: str):
        """Obtiene un producto por su ID."""
        if producto_id not in self.productos:
            raise KeyError("Producto no encontrado")
        return self.productos[producto_id]

    def realizar_pedido(self, cliente_id: str, items: list):
        """
        Realiza un pedido para un cliente.
        Args:
            cliente_id (str): ID del cliente.
            items (list): Lista de tuplas (producto_id, cantidad).
        Returns:
            Pedido realizado.
        """
        if cliente_id not in self.usuarios:
            raise ValueError("Cliente no existe")
        cliente = self.usuarios[cliente_id]
        if not isinstance(cliente, Cliente):
            raise ValueError("Solo clientes pueden hacer pedidos")
        if not items:
            raise ValueError("El pedido debe tener productos")

        lineas = []
        for pid, cantidad in items:
            producto = self.obtener_producto(pid)
            if not producto.hay_stock(cantidad):
                raise ValueError(f"Stock insuficiente para {producto.nombre}")
            lineas.append(PedidoItem(pid, producto.nombre, producto.precio, cantidad))

        for pid, cantidad in items:
            self.productos[pid].actualizar_stock(-cantidad)

        pedido = Pedido(cliente_id, lineas, cliente.nombre)
        self.pedidos[pedido.id] = pedido
        return pedido

    def listar_pedidos_usuario(self, cliente_id: str):
        """Devuelve los pedidos realizados por un cliente, ordenados por fecha."""
        return sorted([p for p in self.pedidos.values() if p.cliente_id == cliente_id], key=lambda p: p.fecha)

    def listar_usuarios(self):
        """Devuelve la lista de usuarios registrados en la tienda."""
        return list(self.usuarios.values())

