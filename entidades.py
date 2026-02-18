class Usuario:
    def __init__(self, id, nombres, apellidos, username, password, rol, primer_ingreso=True):
        self.id = int(id)
        self.nombres = nombres
        self.apellidos = apellidos
        self.username = username
        self.password = password
        self.rol = rol
        self.primer_ingreso = primer_ingreso

class Producto:
    def __init__(self, id, nombre, precio, stock, categoria_id, activo=True):
        self.id = int(id)
        self.nombre = nombre
        self.precio = float(precio)
        self.stock = int(stock)
        self.categoria_id = int(categoria_id)
        self.activo = activo

class Categoria:
    def __init__(self, id, nombre):
        self.id = int(id)
        self.nombre = nombre

from datetime import datetime

class Factura:
    def __init__(self, id, usuario_id, fecha=None, total=0):
        self.id = int(id)
        self.usuario_id = int(usuario_id)
        self.fecha = fecha if fecha else datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.total = float(total)

class ItemFactura:
    def __init__(self, id, factura_id, producto_nombre, cantidad, precio_unitario, subtotal):
        self.id = int(id)
        self.factura_id = int(factura_id)
        self.producto_nombre = producto_nombre
        self.cantidad = int(cantidad)
        self.precio_unitario = float(precio_unitario)
        self.subtotal = float(subtotal)
