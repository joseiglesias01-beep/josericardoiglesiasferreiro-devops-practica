from models.Producto import ProductoElectronico, ProductoRopa
from models.Usuario import Cliente, Administrador
from Services.Tienda_service import TiendaService


def imprimir_inventario(tienda):
    """Imprime el inventario de productos de la tienda."""
    print("\n=== INVENTARIO ===")
    for p in tienda.listar_productos():
        print(p)


def imprimir_pedidos_cliente(tienda, cliente_id):
    """Imprime los pedidos realizados por un cliente."""
    print("\n=== PEDIDOS DEL CLIENTE ===")
    pedidos = tienda.listar_pedidos_usuario(cliente_id)
    if len(pedidos) == 0:
        print("(sin pedidos)")
    else:
        for p in pedidos:
            print(p)


def imprimir_usuarios(tienda):
    """Imprime la lista de usuarios registrados en la tienda."""
    print("\n=== USUARIOS REGISTRADOS ===")
    for usuario in tienda.listar_usuarios():
        print(usuario)


def main():
    """
    Función principal que ejecuta la lógica de la tienda:
    - Registra usuarios y productos
    - Realiza pedidos
    - Imprime inventario, usuarios y pedidos
    """
    tienda = TiendaService()

    # ----- Usuarios -----
    c1 = tienda.registrar_usuario("cliente", "Ana Pérez", "ana@example.com", direccion_postal="Calle A, Madrid")
    c2 = tienda.registrar_usuario("cliente", "Luis Gómez", "luis@example.com", direccion_postal="Avenida B, Valencia")
    c3 = tienda.registrar_usuario("cliente", "María López", "maria@example.com", direccion_postal="Rúa C, A Coruña")
    admin = tienda.registrar_usuario("administrador", "Admin", "admin@example.com")

    imprimir_usuarios(tienda)

    # ----- Productos -----
    p1 = tienda.agregar_producto(ProductoElectronico("Auriculares", 39.99, 50, 24))
    p2 = tienda.agregar_producto(ProductoElectronico("Monitor 27''", 189.90, 20, 36))
    p3 = tienda.agregar_producto(ProductoRopa("Camiseta", 14.95, 100, "L", "Azul"))
    p4 = tienda.agregar_producto(ProductoRopa("Sudadera", 29.90, 60, "M", "Gris"))
    p5 = tienda.agregar_producto(ProductoElectronico("Teclado", 74.50, 35, 24))

    imprimir_inventario(tienda)

    # ----- Pedidos -----
    pedido1 = tienda.realizar_pedido(c1.id, [(p1.id, 2), (p3.id, 3)])
    print("\n=== PEDIDO 1 ===")
    print(pedido1)

    pedido2 = tienda.realizar_pedido(c2.id, [(p2.id, 1), (p4.id, 2), (p5.id, 1)])
    print("\n=== PEDIDO 2 ===")
    print(pedido2)

    pedido3 = tienda.realizar_pedido(c3.id, [(p3.id, 1), (p4.id, 1), (p1.id, 1)])
    print("\n=== PEDIDO 3 ===")
    print(pedido3)

    # ----- Inventario después de los pedidos -----
    imprimir_inventario(tienda)

    # ----- Historial de un cliente -----
    imprimir_pedidos_cliente(tienda, c1.id)


if __name__ == "__main__":
    """Punto de entrada del programa."""
    main()
