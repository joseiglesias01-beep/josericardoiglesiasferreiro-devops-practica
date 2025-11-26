import uuid

class Usuario:
    """Representa un usuario genérico del sistema."""
    def __init__(self, nombre: str, email: str):
        """
        Inicializa un usuario.
        Args:
            nombre (str): Nombre del usuario.
            email (str): Correo electrónico del usuario.
        """
        self.id = str(uuid.uuid4())
        self.nombre = nombre
        self.email = email

    def is_admin(self):
        """Indica si el usuario es administrador."""
        return False

    def __str__(self):
        """Devuelve una representación en texto del usuario."""
        return f"Usuario(id={self.id}, nombre={self.nombre}, email={self.email})"


class Cliente(Usuario):
    """Representa un cliente con dirección postal."""
    def __init__(self, nombre: str, email: str, direccion_postal: str):
        """
        Inicializa un cliente.
        Args:
            nombre (str): Nombre del cliente.
            email (str): Correo electrónico del cliente.
            direccion_postal (str): Dirección postal del cliente.
        """
        super().__init__(nombre, email)
        self.direccion_postal = direccion_postal

    def __str__(self):
        """Devuelve una representación en texto del cliente."""
        return f"Cliente(id={self.id}, nombre={self.nombre}, email={self.email}, direccion={self.direccion_postal})"


class Administrador(Usuario):
    """Representa un usuario administrador."""
    def __init__(self, nombre: str, email: str):
        """
        Inicializa un administrador.
        Args:
            nombre (str): Nombre del administrador.
            email (str): Correo electrónico del administrador.
        """
        super().__init__(nombre, email)

    def is_admin(self):
        """Indica que el usuario es administrador."""
        return True

    def __str__(self):
        """Devuelve una representación en texto del administrador."""
        return f"Administrador(id={self.id}, nombre={self.nombre}, email={self.email})"
