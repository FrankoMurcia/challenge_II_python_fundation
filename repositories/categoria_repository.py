import csv
from entidades import Categoria


class CategoriaRepository:

    def __init__(self, path):
        self.path = path

    def get_all(self):
        categorias = []
        with open(self.path, newline='', encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                categorias.append(
                    Categoria(row['id'], row['nombre'])
                )
        return categorias
