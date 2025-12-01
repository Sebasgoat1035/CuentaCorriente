import random

class CuentaCorriente:
    def __init__(self, titular: str, saldo: float):
        # validar que el saldo no sea negativo
        if saldo < 0:
            raise ValueError("el saldo inicial no puede ser negativo.")
        
        self.titular = titular
        self.saldo = saldo
        
        # generar número de cuenta aleatorio de 8 dígitos
        self.numero_cuenta = abs(random.randint(10000000, 99999999))

    def set_ingreso(self, ingreso: float):
        # validar ingreso positivo
        if ingreso <= 0:
            raise ValueError("el ingreso debe ser positivo.")
        
        # sumar al saldo
        self.saldo += ingreso
        print(f"ingreso exitoso de {ingreso}.")

    def set_retiro(self, retiro: float):
        # validar retiro positivo
        if retiro <= 0:
            raise ValueError("el retiro debe ser positivo.")
        
        # validar saldo suficiente
        if retiro > self.saldo:
            raise ValueError("fondos insuficientes.")
        
        # restar del saldo
        self.saldo -= retiro
        print(f"retiro exitoso de {retiro}.")

    def transferencia(self, otra_cuenta, monto: float):
        # validar monto positivo
        if monto <= 0:
            raise ValueError("el monto debe ser positivo.")
        
        # validar fondos
        if monto > self.saldo:
            raise ValueError("fondos insuficientes para la transferencia.")
        
        # mover el dinero entre cuentas
        self.saldo -= monto
        otra_cuenta.saldo += monto
        print(f"transferencia exitosa de {monto} a {otra_cuenta.titular}.")

    def get_datos_cuenta(self) -> str:
        # devolver los datos en formato de texto
        return f"titular: {self.titular}, cuenta n° {self.numero_cuenta}, saldo: {self.saldo:.2f}"
