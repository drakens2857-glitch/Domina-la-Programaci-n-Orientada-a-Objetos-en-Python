class SistemaBancario:
    def __init__(self, numero_cuenta, titular):
        self.numero_cuenta = numero_cuenta
        self.titular = titular
        self._banco = "SENA Bank"
        self._sucursal = "Mosquera"
        self.__saldo = 0.0
        self.__pin = None
        self.__intentos_fallidos = 0
        self.__bloqueada = False

    def establecer_pin(self, pin_nuevo):
        if len(str(pin_nuevo)) == 4:
            self.__pin = pin_nuevo
            return "✓ PIN establecido correctamente"
        return "El PIN debe tener 4 dígitos"

    def verificar_pin(self, pin_ingresado):
        if self.__bloqueada:
            return "Cuenta bloqueada. Contacte al banco"
        if pin_ingresado == self.__pin:
            self.__intentos_fallidos = 0
            return True
        self.__intentos_fallidos += 1
        if self.__intentos_fallidos >= 3:
            self.__bloqueada = True
            return "Cuenta bloqueada por múltiples intentos fallidos"
        return f"PIN incorrecto. Intento {self.__intentos_fallidos}/3"

    def depositar(self, cantidad, pin):
        verificacion = self.verificar_pin(pin)
        if verificacion != True:
            return verificacion
        if cantidad > 0:
            self.__saldo += cantidad
            return f"✓ Depósito exitoso. Nuevo saldo: ${self.__saldo}"
        return "Cantidad inválida"

    def consultar_saldo(self, pin):
        verificacion = self.verificar_pin(pin)
        if verificacion != True:
            return verificacion
        return f"Saldo actual: ${self.__saldo}"

    def desbloquear(self, codigo_banco):
        if codigo_banco == "SENA2024":
            self.__bloqueada = False
            self.__intentos_fallidos = 0
            return "✓ Cuenta desbloqueada"
        return "Código incorrecto"


cuenta = SistemaBancario("001234", "María García")
print(cuenta.establecer_pin(1234))
print(cuenta.depositar(1000, 1234))
print(cuenta.consultar_saldo(1234))

print("\n--- Intentando con PIN incorrecto ---")
print(cuenta.consultar_saldo(0000))
print(cuenta.consultar_saldo(1111))
print(cuenta.consultar_saldo(2222))

print("\n--- Desbloqueando ---")
print(cuenta.desbloquear("SENA2024"))
