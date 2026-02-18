import csv
from entidades import ItemFactura


class ItemFacturaRepository:

    def __init__(self, path):
        self.path = path

    def get_all(self):
        items = []
        with open(self.path, newline='', encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                items.append(
                    ItemFactura(
                        row['id'],
                        row['factura_id'],
                        row['producto_nombre'],
                        row['cantidad'],
                        row['precio_unitario'],
                        row['subtotal']
                    )
                )
        return items

    def generar_id(self):
        items = self.get_all()
        return 1 if not items else max(i.id for i in items) + 1

    def save(self, item):
        with open(self.path, 'a', newline='', encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([
                item.id,
                item.factura_id,
                item.producto_nombre,
                item.cantidad,
                item.precio_unitario,
                item.subtotal
            ])
