from src.model.admin_model import AdminModel
from utils.validators import validar_campos_vacios


class LoginController:
    def __init__(self):
        # El controlador instancia su propio modelo
        self.model = AdminModel()

    def acceder(self, usuario, password):
        """Procesa el intento de login"""
        # 1. Validaciones previas usando tus utilidades
        valido, mensaje = validar_campos_vacios(Usuario=usuario, Password=password)
        if not valido:
            return False, mensaje

        # 2. Petición al modelo
        if self.model.verificar_credenciales(usuario, password):
            return True, "Acceso concedido"
        else:
            return False, "Usuario o contraseña incorrectos"