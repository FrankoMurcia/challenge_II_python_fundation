import csv
from entidades import Producto


class ProductoRepository:

    def __init__(self, path):
        self.path = path

    def get_all(self):
        productos = []
        with open(self.path, newline='', encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                productos.append(
                    Producto(
                        row['id'],
                        row['nombre'],
                        row['precio'],
                        row['stock'],
                        row['categoria_id'],
                        row['activo'] == 'True'
                    )
                )
        return productos

    def save_all(self, productos):
        with open(self.path, 'w', newline='', encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(['id','nombre','precio','stock','categoria_id','activo'])
            for p in productos:
                writer.writerow([p.id,p.nombre,p.precio,p.stock,p.categoria_id,p.activo])

    def generar_id(self):
        productos = self.get_all()
        return 1 if not productos else max(p.id for p in productos) + 1
