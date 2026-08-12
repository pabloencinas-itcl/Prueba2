from models import ToyRepository, ShoppingCart
from view import ConsoleView


class StoreController:
    """
    Coordina el Modelo (ToyRepository, ShoppingCart) y la Vista (ConsoleView).
    Contiene el flujo de la aplicación (patrón MVC).
    """

    def __init__(self):
        self.repository = ToyRepository()
        self.cart = ShoppingCart()
        self.view = ConsoleView()

    def run(self):
        options = {
            "1": self.show_catalog,
            "2": self.add_to_cart,
            "3": self.show_cart,
            "4": self.checkout,
        }
        while True:
            self.view.show_menu()
            option = self.view.ask_option()
            if option == "5":
                self.view.show_message("¡Gracias por visitar la tienda!")
                break
            action = options.get(option)
            if action:
                action()
            else:
                self.view.show_message("Opción no válida.")

    def show_catalog(self):
        self.view.show_catalog(self.repository.get_all())

    def add_to_cart(self):
        self.show_catalog()
        toy_id = self.view.ask_toy_id()
        toy = self.repository.get_by_id(toy_id)
        if not toy:
            self.view.show_message("Juguete no encontrado.")
            return
        quantity = self.view.ask_quantity()
        if quantity <= 0 or quantity > toy.stock:
            self.view.show_message("Cantidad no disponible.")
            return
        self.cart.add_item(toy, quantity)
        self.view.show_message(f"{toy.name} añadido al carrito.")

    def show_cart(self):
        self.view.show_cart(self.cart)

    def checkout(self):
        if self.cart.is_empty():
            self.view.show_message("El carrito está vacío.")
            return
        for item in self.cart.get_items():
            self.repository.reduce_stock(item.toy.id, item.quantity)
        self.view.show_message(f"Compra realizada. Total: {self.cart.total():.2f}€")
        self.cart = ShoppingCart()
