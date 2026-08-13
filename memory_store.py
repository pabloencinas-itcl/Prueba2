from contracts import InventoryAccess
from core import Toy


class InMemoryInventory(InventoryAccess):
    """
    Una forma concreta de cumplir con InventoryAccess: guarda los
    juguetes en una simple lista en memoria. Podría sustituirse por
    una que lea de un fichero o de una base de datos sin que core.py
    tuviera que cambiar ni una línea.
    """

    def __init__(self):
        self._toys = [
            Toy(1, "Peluche Oso", 12.99, 10),
            Toy(2, "Coche Teledirigido", 29.99, 5),
            Toy(3, "Puzzle 500 piezas", 9.50, 20),
            Toy(4, "Muñeca Interactiva", 24.99, 7),
            Toy(5, "Lego Set Espacial", 45.00, 3),
        ]

    def list_toys(self):
        return self._toys

    def find_toy(self, toy_id):
        return next((t for t in self._toys if t.id == toy_id), None)

    def decrease_stock(self, toy_id, quantity):
        toy = self.find_toy(toy_id)
        if toy and toy.stock >= quantity:
            toy.stock -= quantity
            return True
        return False
