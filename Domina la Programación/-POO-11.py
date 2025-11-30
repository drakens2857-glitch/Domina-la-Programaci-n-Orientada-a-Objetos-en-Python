class MetodoPago:
    def __init__(self, monto):
        self.monto = monto

    def procesar_pago(self):
        pass

    def generar_comprobante(self):
        return f"Comprobante de pago: ${self.monto}"


class TarjetaCredito(MetodoPago):
    def __init__(self, monto, numero_tarjeta, nombre_titular):
        super().__init__(monto)
        self.numero_tarjeta = numero_tarjeta[-4:]
        self.nombre_titular = nombre_titular

    def procesar_pago(self):
        return f"Procesando ${self.monto} con tarjeta **** {self.numero_tarjeta}"

    def generar_comprobante(self):
        base = super().generar_comprobante()
        return f"{base}\nTarjeta: **** {self.numero_tarjeta}\nTitular: {self.nombre_titular}"


class Efectivo(MetodoPago):
    def __init__(self, monto, monto_recibido):
        super().__init__(monto)
        self.monto_recibido = monto_recibido
        self.cambio = monto_recibido - monto

    def procesar_pago(self):
        return f"Recibido ${self.monto_recibido} en efectivo. Cambio: ${self.cambio}"

    def generar_comprobante(self):
        base = super().generar_comprobante()
        return f"{base}\nEfectivo recibido: ${self.monto_recibido}\nCambio: ${self.cambio}"


class PagoMovil(MetodoPago):
    def __init__(self, monto, numero_telefono, aplicacion):
        super().__init__(monto)
        self.numero_telefono = numero_telefono
        self.aplicacion = aplicacion

    def procesar_pago(self):
        return f"Procesando ${self.monto} vía {self.aplicacion}"

    def generar_comprobante(self):
        base = super().generar_comprobante()
        return f"{base}\nAplicación: {self.aplicacion}\nTeléfono: {self.numero_telefono}"


class Transferencia(MetodoPago):
    def __init__(self, monto, banco, numero_cuenta):
        super().__init__(monto)
        self.banco = banco
        self.numero_cuenta = numero_cuenta[-4:]

    def procesar_pago(self):
        return f"Transferencia de ${self.monto} desde {self.banco}"

    def generar_comprobante(self):
        base = super().generar_comprobante()
        return f"{base}\nBanco: {self.banco}\nCuenta: **** {self.numero_cuenta}"


class SistemaPagos:
    def __init__(self):
        self.pagos_procesados = []

    def procesar(self, metodo_pago):
        print(f"\n{metodo_pago.procesar_pago()}")
        print(metodo_pago.generar_comprobante())
        self.pagos_procesados.append(metodo_pago)

    def total_procesado(self):
        return sum(pago.monto for pago in self.pagos_procesados)


sistema = SistemaPagos()

pago1 = TarjetaCredito(150000, "1234567812345678", "Juan Pérez")
pago2 = Efectivo(50000, 100000)
pago3 = PagoMovil(75000, "3001234567", "Nequi")
pago4 = Transferencia(200000, "Bancolombia", "1234567890")

print("=== SISTEMA DE PAGOS ===")
sistema.procesar(pago1)
sistema.procesar(pago2)
sistema.procesar(pago3)
sistema.procesar(pago4)

print("\n=== RESUMEN ===")
print(f"Total procesado: ${sistema.total_procesado():,}")
