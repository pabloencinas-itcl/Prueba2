from items import Toy


class ToyCatalog:
    """Gestiona el conjunto de juguetes disponibles en la tienda."""

    def __init__(self):
        self._toys = [
            Toy(1, "Peluche Oso", 12.99, "Peluches", 10),
            Toy(2, "Coche Teledirigido", 29.99, "Radiocontrol", 5),
            Toy(3, "Puzzle 500 piezas", 9.50, "Puzzles", 20),
            Toy(4, "Muñeca Interactiva", 24.99, "Muñecas", 7),
            Toy(5, "Lego Set Espacial", 45.00, "Construcción", 3),
            Toy(6, "Dinosaurio de juguete", 8.75, "Figuras", 15),
        ]

    def all(self):
        return self._toys

    def by_category(self, category):
        return [t for t in self._toys if t.category.lower() == category.lower()]

    def categories(self):
        return sorted(set(t.category for t in self._toys))

    def find(self, toy_id):
        return next((t for t in self._toys if t.id == toy_id), None)

    def reduce_stock(self, toy_id, quantity):
        toy = self.find(toy_id)
        if toy and toy.stock >= quantity:
            toy.stock -= quantity
            return True
        return False
