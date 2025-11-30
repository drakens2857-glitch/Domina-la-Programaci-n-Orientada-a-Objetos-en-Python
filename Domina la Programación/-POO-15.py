from abc import ABC, abstractmethod
from datetime import datetime

class Notificador(ABC):
    def __init__(self, titulo):
        self.titulo = titulo
        self.fecha_envio = None

    @abstractmethod
    def enviar(self, destinatario, mensaje):
        pass

    @abstractmethod
    def validar_destinatario(self, destinatario):
        pass

    def registrar_envio(self):
        self.fecha_envio = datetime.now()
        return f"Registrado envío: {self.fecha_envio}"


class NotificadorEmail(Notificador):
    def __init__(self):
        super().__init__("Notificador por Email")

    def validar_destinatario(self, destinatario):
        return "@" in destinatario and "." in destinatario

    def enviar(self, destinatario, mensaje):
        if not self.validar_destinatario(destinatario):
            return "Destinatario inválido"
        registro = self.registrar_envio()
        return f"Enviando email a {destinatario}: {mensaje}\n{registro}"


class NotificadorSMS(Notificador):
    def __init__(self):
        super().__init__("Notificador por SMS")

    def validar_destinatario(self, destinatario):
        return destinatario.isdigit() and len(destinatario) >= 7

    def enviar(self, destinatario, mensaje):
        if not self.validar_destinatario(destinatario):
            return "Número inválido"
        registro = self.registrar_envio()
        return f"Enviando SMS a {destinatario}: {mensaje}\n{registro}"


class NotificadorPush(Notificador):
    def __init__(self):
        super().__init__("Notificador Push")

    def validar_destinatario(self, destinatario):
        return isinstance(destinatario, str) and len(destinatario) > 0

    def enviar(self, destinatario, mensaje):
        if not self.validar_destinatario(destinatario):
            return "ID de dispositivo inválido"
        registro = self.registrar_envio()
        return f"Enviando notificación Push a {destinatario}: {mensaje}\n{registro}"


email = NotificadorEmail()
sms = NotificadorSMS()
push = NotificadorPush()

print(email.enviar("usuario@example.com", "Hola desde Email"))
print(sms.enviar("3001234567", "Hola desde SMS"))
print(push.enviar("Device123", "Hola desde Push"))
