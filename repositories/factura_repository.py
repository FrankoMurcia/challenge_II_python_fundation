import csv
from entidades import Factura


class FacturaRepository:

    def __init__(self, path):
        self.path = path

    def get_all(self):
        facturas = []
        with open(self.path, newline='', encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                facturas.append(
                    Factura(row['id'], row['usuario_id'], row['fecha'], row['total'])
                )
        return facturas

    def save(self, factura):
        with open(self.path, 'a', newline='', encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([factura.id,factura.usuario_id,factura.fecha,factura.total])

    def generar_id(self):
        facturas = self.get_all()
        return 1 if not facturas else max(f.id for f in facturas) + 1
