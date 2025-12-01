from cuentaCorriente import CuentaCorriente

def main():
    # crear cuentas
    cuenta1 = CuentaCorriente("juan perez", 1000.0)
    cuenta2 = CuentaCorriente("donato perez", 1000.0)

    # hacer una transferencia
    cuenta1.transferencia(cuenta2, 200.0)

    # mostrar datos de cada cuenta
    print(cuenta1.get_datos_cuenta())
    print(cuenta2.get_datos_cuenta())

# ejecutar el programa
if __name__ == "__main__":
    main()
