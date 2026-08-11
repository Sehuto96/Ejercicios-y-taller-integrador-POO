class CuentaBancaria:
    # Constructor de la clase
    def __init__(self, titular, saldo=0):
        # El guion bajo indica que son atributos internos de la clase.
        self._titular = titular
        self._saldo = saldo

    # Propiedad para consultar el titular
    @property
    def titular(self):
        # Permite obtener el titular, pero no modificarlo directamente.
        return self._titular

    # Propiedad para consultar el saldo
    @property
    def saldo(self):
        return self._saldo

    # Setter para controlar cómo se modifica el saldo
    @saldo.setter
    def saldo(self, nuevo_saldo):
        # No permitimos que el saldo sea menor que cero.
        if nuevo_saldo < 0:
            raise ValueError("El saldo no puede ser negativo")

        self._saldo = nuevo_saldo

    # Método para depositar dinero
    def depositar(self, cantidad):
        # El depósito solamente se realiza si la cantidad es positiva.
        if cantidad > 0:
            self._saldo += cantidad
            return True

        return False

    # Método para retirar dinero
    def retirar(self, cantidad):
        # Se puede retirar solamente si hay suficiente saldo.
        if cantidad > 0 and cantidad <= self._saldo:
            self._saldo -= cantidad
            return True

        return False


# Crear una cuenta con un saldo inicial de 100000
cuenta = CuentaBancaria("Sebastian", 100000)

# Consultar los datos de la cuenta
print("Titular:", cuenta.titular)
print("Saldo inicial:", cuenta.saldo)

# Realizar un depósito
if cuenta.depositar(50000):
    print("Depósito realizado correctamente")

print("Saldo después del depósito:", cuenta.saldo)

# Realizar un retiro
if cuenta.retirar(30000):
    print("Retiro realizado correctamente")

print("Saldo después del retiro:", cuenta.saldo)

# Intentar establecer un saldo negativo
try:
    cuenta.saldo = -5000
except ValueError as error:
    print(error)