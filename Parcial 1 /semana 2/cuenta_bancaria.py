class CuentaBancaria:
    """Representa una cuenta bancaria del mundo real con operaciones básicas."""

    def __init__(self, titular: str, numero_cuenta: str, saldo_inicial: float = 0.0):
        """Inicializa los atributos de la cuenta bancaria."""
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo_inicial
        self.activa = True

    def depositar(self, monto: float) -> None:
        """Agrega un monto positivo al saldo de la cuenta."""
        if not self.activa:
            print(f"[{self.numero_cuenta}] Error: La cuenta está inactiva.")
            return

        if monto > 0:
            self.saldo += monto
            print(f"[{self.numero_cuenta}] Depósito de ${monto:.2f} realizado. Saldo actual: ${self.saldo:.2f}")
        else:
            print(f"[{self.numero_cuenta}] El monto a depositar debe ser mayor a $0.00.")

    def retirar(self, monto: float) -> None:
        """Descuenta un monto del saldo si existen fondos suficientes."""
        if not self.activa:
            print(f"[{self.numero_cuenta}] Error: La cuenta está inactiva.")
            return

        if monto <= 0:
            print(f"[{self.numero_cuenta}] El monto a retirar debe ser mayor a $0.00.")
        elif monto > self.saldo:
            print(f"[{self.numero_cuenta}] Fondos insuficientes. Saldo disponible: ${self.saldo:.2f}")
        else:
            self.saldo -= monto
            print(f"[{self.numero_cuenta}] Retiro de ${monto:.2f} realizado. Saldo actual: ${self.saldo:.2f}")

    def mostrar_informacion(self) -> None:
        """Muestra en consola los datos y el saldo actual de la cuenta."""
        estado = "Activa" if self.activa else "Inactiva"
        print(f"Titular: {self.titular} | Cuenta: {self.numero_cuenta} | Estado: {estado} | Saldo: ${self.saldo:.2f}")


if __name__ == "__main__":
    # Creación de dos objetos diferentes de la clase CuentaBancaria
    cuenta_1 = CuentaBancaria("Michelle Yzurieta", "EC-001425", 500.00)
    cuenta_2 = CuentaBancaria("Carlos Mendoza", "EC-009832", 150.00)

    # Consulta inicial de estado
    print("--- ESTADO INICIAL ---")
    cuenta_1.mostrar_informacion()
    cuenta_2.mostrar_informacion()

    # Operaciones con el primer objeto
    print("\n--- MOVIMIENTOS CUENTA 1 ---")
    cuenta_1.depositar(250.00)
    cuenta_1.retirar(120.00)

    # Operaciones con el segundo objeto
    print("\n--- MOVIMIENTOS CUENTA 2 ---")
    cuenta_2.depositar(50.00)
    cuenta_2.retirar(300.00)

    # Consulta final de estado
    print("\n--- ESTADO FINAL ---")
    cuenta_1.mostrar_informacion()
    cuenta_2.mostrar_informacion()