from repositories.repositorio import UsuarioRepository
from models.usuario import Usuario
 
class UsuarioServices:
    def __init__(self):
        self.repo = UsuarioRepository()
 
    def crear_usuario(self, nombre):
        if not nombre:
            raise ValueError("El nombre no puede estar vacío")
 
        usuario = Usuario(nombre)
        self.repo.guardar(usuario)
 
    def obtener_usuarios(self):
        return self.repo.listar()