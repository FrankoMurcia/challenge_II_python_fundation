
from repositories.usuario_repository import UsuarioRepository
from repositories.producto_repository import ProductoRepository
from repositories.categoria_repository import CategoriaRepository
from repositories.factura_repository import FacturaRepository
from repositories.item_factura_repository import ItemFacturaRepository
from entidades import Usuario
from entidades import Producto
from entidades import Factura
from entidades import ItemFactura

usuario_repo = UsuarioRepository("data/usuarios.csv")
producto_repo = ProductoRepository("data/productos.csv")
categoria_repo = CategoriaRepository("data/categorias.csv")
factura_repo = FacturaRepository("data/facturas.csv")
item_repo = ItemFacturaRepository("data/items_facturas.csv")

def login():
    while True:
        username = input("Username: ").strip()
        password = input("Contraseña: ").strip()

        if not username or not password:
            print("No se permiten campos vacíos.")
            continue

        usuarios = usuario_repo.get_all()

        for u in usuarios:
            if u.username == username and u.password == password:
                return u

        print("Credenciales incorrectas. Intente nuevamente.")

def crear_usuario():
    nombres = input("Nombres: ").strip()
    apellidos = input("Apellidos: ").strip()
    password = input("Contraseña inicial: ").strip()
    rol = input("Rol (ADMIN/CLIENTE): ").strip().upper()

    if not nombres or not apellidos or not password:
        print("Campos obligatorios.")
        return

    if rol not in ["ADMIN", "CLIENTE"]:
        print("Rol inválido.")
        return

    nuevo_id = usuario_repo.generar_id()


    nombres_split = nombres.strip().split()
    iniciales_nombres = ''.join([n[0].upper() for n in nombres_split])


    apellidos_split = apellidos.strip().split()
    iniciales_apellidos = ''.join([a[0].upper() for a in apellidos_split])

    username = f"{iniciales_nombres}{iniciales_apellidos}{nuevo_id}"

    nuevo_usuario = Usuario(nuevo_id, nombres, apellidos, username, password, rol, True)

    usuarios = usuario_repo.get_all()
    usuarios.append(nuevo_usuario)
    usuario_repo.save_all(usuarios)

    print(f"Usuario creado correctamente. Username generado automáticamente: {username}")

def crear_producto():
    nombre = input("Nombre: ").strip()
    if not nombre:
        print("Nombre obligatorio.")
        return

    try:
        precio = float(input("Precio: "))
        if precio <= 0:
            print("Precio debe ser mayor que 0.")
            return
    except:
        print("Precio inválido.")
        return

    try:
        stock = int(input("Existencia: "))
        if stock < 0:
            print("Stock no puede ser negativo.")
            return
    except:
        print("Stock inválido.")
        return

    categorias = categoria_repo.get_all()
    print("Categorías disponibles:")
    for c in categorias:
        print(f"{c.id} - {c.nombre}")

    try:
        categoria_id = int(input("Seleccione ID categoría: "))
    except:
        print("ID inválido.")
        return

    if not any(c.id == categoria_id for c in categorias):
        print("Categoría no existe.")
        return

    nuevo_id = producto_repo.generar_id()
    nuevo_producto = Producto(nuevo_id, nombre, precio, stock, categoria_id, True)

    productos = producto_repo.get_all()
    productos.append(nuevo_producto)
    producto_repo.save_all(productos)

    print("Producto creado correctamente.")


def actualizar_producto():
    productos = producto_repo.get_all()

    print("Productos activos:")
    for p in productos:
        if p.activo:
            print(p.id, p.nombre, p.precio, p.stock)

    try:
        id_prod = int(input("ID producto a actualizar: "))
    except:
        print("ID inválido.")
        return

    for p in productos:
        if p.id == id_prod and p.activo:
            p.nombre = input("Nuevo nombre: ").strip()
            try:
                p.precio = float(input("Nuevo precio: "))
                p.stock = int(input("Nuevo stock: "))
            except:
                print("Datos inválidos.")
                return

            if p.precio <= 0 or p.stock < 0:
                print("Valores inválidos.")
                return

            producto_repo.save_all(productos)
            print("Producto actualizado.")
            return

    print("Producto no encontrado.")


def eliminar_producto():
    productos = producto_repo.get_all()

    print("Productos activos:")
    for p in productos:
        if p.activo:
            print(p.id, p.nombre)

    try:
        id_prod = int(input("ID producto a eliminar: "))
    except:
        print("ID inválido.")
        return

    for p in productos:
        if p.id == id_prod and p.activo:
            p.activo = False
            producto_repo.save_all(productos)
            print("Producto inactivado.")
            return

    print("Producto no encontrado.")


def informe_productos():
    productos = producto_repo.get_all()
    categorias = {c.id: c.nombre for c in categoria_repo.get_all()}

    print("\n--- LISTA DE PRODUCTOS ---")
    for p in productos:
        if p.activo:
            print(f"{p.nombre} | {categorias[p.categoria_id]} | Precio: {p.precio} | Stock: {p.stock}")

    print("\n--- PRODUCTOS AGOTADOS ---")
    for p in productos:
        if p.activo and p.stock == 0:
            print(p.nombre)

def primer_ingreso(usuario):
    print("Debe cambiar su contraseña antes de continuar.")

    while True:
        nueva = input("Nueva contraseña: ").strip()
        confirmar = input("Confirmar contraseña: ").strip()

        if not nueva or nueva != confirmar:
            print("Contraseñas no coinciden o vacías.")
        else:
            usuarios = usuario_repo.get_all()
            for u in usuarios:
                if u.id == usuario.id:
                    u.password = nueva
                    u.primer_ingreso = False
                    usuario_repo.save_all(usuarios)
                    print("Contraseña actualizada correctamente.")
                    return

def comprar(usuario):
    productos = producto_repo.get_all()
    categorias = categoria_repo.get_all()

    carrito = []
    total = 0

    print("\nCategorías disponibles:")
    for c in categorias:
        print(f"{c.id} - {c.nombre}")

    try:
        cat_id = int(input("Seleccione categoría: "))
    except:
        print("Categoría inválida.")
        return

    productos_categoria = [p for p in productos if p.categoria_id == cat_id and p.activo]

    if not productos_categoria:
        print("No hay productos en esta categoría.")
        return

    print("\nProductos:")
    for p in productos_categoria:
        estado = "AGOTADO" if p.stock == 0 else f"Stock: {p.stock}"
        print(f"{p.id} - {p.nombre} - {p.precio} - {estado}")

    try:
        id_prod = int(input("Seleccione producto: "))
    except:
        print("ID inválido.")
        return

    for p in productos_categoria:
        if p.id == id_prod:
            if p.stock == 0:
                print("Producto AGOTADO.")
                return

            try:
                cantidad = int(input("Cantidad: "))
            except:
                print("Cantidad inválida.")
                return

            if cantidad <= 0 or cantidad > p.stock:
                print("Cantidad inválida.")
                return

            subtotal = cantidad * p.precio
            carrito.append((p, cantidad, subtotal))
            total += subtotal
            break

    if not carrito:
        print("Producto no encontrado.")
        return

    print("\n--- RESUMEN ---")
    for item in carrito:
        print(f"{item[0].nombre} x{item[1]} = {item[2]}")

    print("TOTAL:", total)

    confirmar = input("Confirmar compra (s/n): ").lower()

    if confirmar == "s":
        factura_id = factura_repo.generar_id()
        factura = Factura(factura_id, usuario.id, None, total)
        factura_repo.save(factura)

        item_id = item_repo.generar_id()

        for item in carrito:
            producto = item[0]
            cantidad = item[1]
            subtotal = item[2]

            nuevo_item = ItemFactura(
                item_id,
                factura_id,
                producto.nombre,
                cantidad,
                producto.precio,
                subtotal
            )

            item_repo.save(nuevo_item)
            producto.stock -= cantidad
            item_id += 1

        producto_repo.save_all(productos)

        print("Compra realizada con éxito.")
    else:
        print("Compra cancelada.")

def ver_facturas(usuario):
    facturas = factura_repo.get_all()
    items = item_repo.get_all()

    for f in facturas:
        if f.usuario_id == usuario.id:
            print(f"\nFactura ID: {f.id}")
            print("Fecha:", f.fecha)
            print("Total:", f.total)

            for i in items:
                if i.factura_id == f.id:
                    print(f" - {i.producto_nombre} | Cantidad: {i.cantidad} | Precio: {i.precio_unitario} | Subtotal: {i.subtotal}")

def menu_admin():
    while True:
        print("\n--- MENÚ ADMIN ---")
        print("1. Crear usuario")
        print("2. Crear producto")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Informe productos")
        print("6. Cerrar sesión")

        op = input("Opción: ")

        if op == "1":
            crear_usuario()
        elif op == "2":
            crear_producto()
        elif op == "3":
            actualizar_producto()
        elif op == "4":
            eliminar_producto()
        elif op == "5":
            informe_productos()
        elif op == "6":
            break
        else:
            print("Opción inválida.")

def menu_cliente(usuario):
    if usuario.primer_ingreso:
        primer_ingreso(usuario)

    while True:
        print("\n--- MENÚ CLIENTE ---")
        print("1. Comprar")
        print("2. Ver facturas")
        print("3. Cerrar sesión")

        op = input("Opción: ")

        if op == "1":
            comprar(usuario)
        elif op == "2":
            ver_facturas(usuario)
        elif op == "3":
            break
        else:
            print("Opción inválida.")

def main():
    while True:
        print("\n---SUPERMERCADO ---")
        print("1. Iniciar sesión")
        print("2. Salir")

        opcion = input("Seleccione: ")

        if opcion == "1":
            usuario = login()
            if usuario.rol == "ADMIN":
                menu_admin()
            else:
                menu_cliente(usuario)
        elif opcion == "2":
            print("Saliendo del sistema.")
            break
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()
