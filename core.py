class Toy:
    def __init__(self, id, name, price, stock):
        self.id = id
        self.name = name
        self.price = price
        self.stock = stock


class CartLine:
    def __init__(self, toy, quantity):
        self.toy = toy
        self.quantity = quantity

    @property
    def subtotal(self):
        return self.toy.price * self.quantity


class ShopService:
    """
    Contiene toda la lógica de negocio de la tienda: qué significa
    añadir algo al carrito, cuándo se puede finalizar una compra, etc.

    No sabe nada de cómo se guardan los juguetes ni de cómo se muestran
    los resultados: solo conoce las dos abstracciones que recibe al
    construirse (definidas en contracts.py). Eso hace que este archivo se
    pueda probar o reutilizar sin necesidad de una consola real ni de un
    almacenamiento real.
    """

    def __init__(self, inventory, output):
        self._inventory = inventory
        self._output = output
        self._cart = []

    def show_catalog(self):
        self._output.show_catalog(self._inventory.list_toys())

    def add_to_cart(self, toy_id, quantity):
        toy = self._inventory.find_toy(toy_id)
        if not toy:
            self._output.show_message("Juguete no encontrado.")
            return
        if quantity <= 0 or quantity > toy.stock:
            self._output.show_message("Cantidad no disponible.")
            return
        self._cart.append(CartLine(toy, quantity))
        self._output.show_message(f"{toy.name} añadido al carrito.")

    def show_cart(self):
        total = sum(line.subtotal for line in self._cart)
        self._output.show_cart(self._cart, total)

    def checkout(self):
        if not self._cart:
            self._output.show_message("El carrito está vacío.")
            return
        total = sum(line.subtotal for line in self._cart)
        for line in self._cart:
            self._inventory.decrease_stock(line.toy.id, line.quantity)
        self._output.show_message(f"Compra realizada. Total: {total:.2f}€")
        self._cart = []
