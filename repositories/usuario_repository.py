import csv
from entidades import Usuario


class UsuarioRepository:

    def __init__(self, path):
        self.path = path

    def get_all(self):
        usuarios = []
        with open(self.path, newline='', encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                usuarios.append(
                    Usuario(
                        row['id'],
                        row['nombres'],
                        row['apellidos'],
                        row['username'],
                        row['password'],
                        row['rol'],
                        row['primer_ingreso'] == 'True'
                    )
                )
        return usuarios

    def save_all(self, usuarios):
        with open(self.path, 'w', newline='', encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(['id','nombres','apellidos','username','password','rol','primer_ingreso'])
            for u in usuarios:
                writer.writerow([u.id,u.nombres,u.apellidos,u.username,u.password,u.rol,u.primer_ingreso])

    def generar_id(self):
        usuarios = self.get_all()
        return 1 if not usuarios else max(u.id for u in usuarios) + 1
