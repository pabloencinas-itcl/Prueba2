from catalog import ToyCatalog
from cart import PurchaseCart
from items import GiftWrapAddon, PersonalizationAddon, ExtendedWarrantyAddon, BatteryPackAddon

AVAILABLE_ADDONS = {
    "1": GiftWrapAddon,
    "2": PersonalizationAddon,
    "3": ExtendedWarrantyAddon,
    "4": BatteryPackAddon,
}


class StoreApp:
    def __init__(self):
        self.catalog = ToyCatalog()
        self.cart = PurchaseCart()

    def run(self):
        actions = {
            "1": self._show_catalog,
            "2": self._add_to_cart,
            "3": self._show_cart,
            "4": self._checkout,
        }
        while True:
            self._print_menu()
            choice = input("Elige una opción: ")
            if choice == "5":
                print("¡Gracias por tu visita!")
                break
            action = actions.get(choice)
            if action:
                action()
            else:
                print("Opción no válida.")

    def _print_menu(self):
        print("\n===== TIENDA DE JUGUETES =====")
        print("1. Ver catálogo")
        print("2. Añadir juguete al carrito")
        print("3. Ver carrito")
        print("4. Finalizar compra")
        print("5. Salir")

    def _show_catalog(self):
        print("\n--- Catálogo ---")
        for toy in self.catalog.all():
            print(toy)

    def _add_to_cart(self):
        self._show_catalog()
        try:
            toy_id = int(input("ID del juguete: "))
        except ValueError:
            print("ID no válido.")
            return
        toy = self.catalog.find(toy_id)
        if not toy:
            print("Juguete no encontrado.")
            return
        try:
            quantity = int(input("Cantidad: "))
        except ValueError:
            print("Cantidad no válida.")
            return
        if quantity <= 0 or quantity > toy.stock:
            print("Cantidad no disponible.")
            return

        item = toy
        print("\n¿Quieres añadir algún extra? (puedes elegir varios, uno a uno)")
        print("1. Envoltorio de regalo (+2.50€)")
        print("2. Grabado personalizado (+4.00€)")
        print("3. Garantía extendida (+5.99€)")
        print("4. Pack de pilas (+1.99€)")
        print("0. Ninguno / continuar")
        while True:
            option = input("Extra a añadir (0 para terminar): ")
            if option == "0":
                break
            addon_class = AVAILABLE_ADDONS.get(option)
            if addon_class:
                item = addon_class(item)
                print(f"Añadido: {addon_class.EXTRA_NAME}")
            else:
                print("Opción no válida.")

        self.cart.add(item, quantity)
        print(f"\nAñadido al carrito: {item.get_description()} x{quantity} "
              f"= {item.get_price() * quantity:.2f}€")

    def _show_cart(self):
        print("\n--- Tu carrito ---")
        if self.cart.is_empty():
            print("El carrito está vacío.")
            return
        for line in self.cart.lines():
            print(f"{line.item.get_description()} x{line.quantity} = {line.subtotal:.2f}€")
        print(f"TOTAL: {self.cart.total():.2f}€")

    def _checkout(self):
        if self.cart.is_empty():
            print("El carrito está vacío.")
            return
        print("\n--- Resumen de compra ---")
        for line in self.cart.lines():
            print(f"{line.item.get_description()} x{line.quantity} = {line.subtotal:.2f}€")
            base_toy = line.item.get_base_toy()
            self.catalog.reduce_stock(base_toy.id, line.quantity)
        print(f"TOTAL: {self.cart.total():.2f}€")
        print("Compra realizada. ¡Gracias!")
        self.cart.clear()
