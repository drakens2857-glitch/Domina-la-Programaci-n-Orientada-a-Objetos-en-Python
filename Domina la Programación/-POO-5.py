class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self.__saldo = saldo_inicial
        self.historial = []

    def depositar(self, cantidad):
        if cantidad > 0:
            self.__saldo += cantidad
            self.__registrar_movimiento(f"Depósito: +${cantidad}")
            return f"✓ Depositado: ${cantidad}. Nuevo saldo: ${self.__saldo}"
        return "La cantidad debe ser positiva"

    def retirar(self, cantidad):
        if cantidad <= 0:
            return "La cantidad debe ser positiva"
        if cantidad > self.__saldo:
            return "Fondos insuficientes"
        self.__saldo -= cantidad
        self.__registrar_movimiento(f"Retiro: -${cantidad}")
        return f"✓ Retirado: ${cantidad}. Nuevo saldo: ${self.__saldo}"

    def consultar_saldo(self):
        return f"Saldo de {self.titular}: ${self.__saldo}"

    def __registrar_movimiento(self, descripcion):
        from datetime import datetime
        registro = {
            'fecha': datetime.now(),
            'descripcion': descripcion
        }
        self.historial.append(registro)

    def ver_historial(self):
        if not self.historial:
            return "No hay movimientos registrados"
        resultado = f"Historial de {self.titular}:\n"
        for mov in self.historial:
            resultado += f" • {mov['fecha'].strftime('%d/%m/%Y %H:%M')} - {mov['descripcion']}\n"
        return resultado


mi_cuenta = CuentaBancaria("Juan Pérez", 1000)
print(mi_cuenta.depositar(500))
print(mi_cuenta.retirar(200))
print(mi_cuenta.consultar_saldo())
print(mi_cuenta.ver_historial())
