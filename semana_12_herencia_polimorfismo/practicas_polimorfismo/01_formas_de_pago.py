"""Practica resuelta 1: cada forma de pago calcula su total."""


class FormaDePago:
    def total_con_comision(self, monto):
        return monto


class Efectivo(FormaDePago):
    def total_con_comision(self, monto):
        return monto


class Tarjeta(FormaDePago):
    def total_con_comision(self, monto):
        return monto * 1.05


class BilleteraDigital(FormaDePago):
    def total_con_comision(self, monto):
        return monto * 1.02


pagos = [Efectivo(), Tarjeta(), BilleteraDigital()]
monto = 20.00
for pago in pagos:
    print("Total:", round(pago.total_con_comision(monto), 2))
