class CartLine:
    def __init__(self, item, quantity):
        self.item = item
        self.quantity = quantity

    @property
    def subtotal(self):
        return self.item.get_price() * self.quantity


class PurchaseCart:
    """
    Carrito de la compra. Cada línea puede contener un juguete tal cual,
    o un juguete con uno o varios extras aplicados encima.
    """

    def __init__(self):
        self._lines = []

    def add(self, item, quantity):
        self._lines.append(CartLine(item, quantity))

    def lines(self):
        return self._lines

    def total(self):
        return sum(line.subtotal for line in self._lines)

    def is_empty(self):
        return len(self._lines) == 0

    def clear(self):
        self._lines = []
