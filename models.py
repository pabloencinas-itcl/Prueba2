class Toy:
    """Representa un juguete disponible en la tienda."""

    def __init__(self, id, name, price, stock):
        self.id = id
        self.name = name
        self.price = price
        self.stock = stock

    def __str__(self):
        return f"[{self.id}] {self.name} - {self.price:.2f}€ (Stock: {self.stock})"


class ToyRepository:
    """
    Encapsula el acceso a los datos de juguetes (Modelo).
    En una versión real, aquí se conectaría a una base de datos.
    """

    def __init__(self):
        self._toys = [
            Toy(1, "Peluche Oso", 12.99, 10),
            Toy(2, "Coche Teledirigido", 29.99, 5),
            Toy(3, "Puzzle 500 piezas", 9.50, 20),
            Toy(4, "Muñeca Interactiva", 24.99, 7),
            Toy(5, "Lego Set Espacial", 45.00, 3),
        ]

    def get_all(self):
        return self._toys

    def get_by_id(self, toy_id):
        return next((t for t in self._toys if t.id == toy_id), None)

    def reduce_stock(self, toy_id, quantity):
        toy = self.get_by_id(toy_id)
        if toy and toy.stock >= quantity:
            toy.stock -= quantity
            return True
        return False


class CartItem:
    """Representa una línea del carrito: un juguete y su cantidad."""

    def __init__(self, toy, quantity):
        self.toy = toy
        self.quantity = quantity

    @property
    def subtotal(self):
        return self.toy.price * self.quantity


class ShoppingCart:
    """Carrito de la compra del usuario."""

    def __init__(self):
        self._items = []

    def add_item(self, toy, quantity):
        for item in self._items:
            if item.toy.id == toy.id:
                item.quantity += quantity
                return
        self._items.append(CartItem(toy, quantity))

    def get_items(self):
        return self._items

    def total(self):
        return sum(item.subtotal for item in self._items)

    def is_empty(self):
        return len(self._items) == 0
