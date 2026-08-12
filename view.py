class ConsoleView:
    """
    Se encarga únicamente de mostrar información por pantalla
    y de recoger la entrada del usuario (Vista).
    No contiene lógica de negocio.
    """

    def show_menu(self):
        print("\n===== TIENDA DE JUGUETES =====")
        print("1. Ver catálogo")
        print("2. Añadir juguete al carrito")
        print("3. Ver carrito")
        print("4. Finalizar compra")
        print("5. Salir")

    def show_catalog(self, toys):
        print("\n--- Catálogo de juguetes ---")
        for toy in toys:
            print(toy)

    def show_cart(self, cart):
        print("\n--- Tu carrito ---")
        if cart.is_empty():
            print("El carrito está vacío.")
            return
        for item in cart.get_items():
            print(f"{item.toy.name} x{item.quantity} = {item.subtotal:.2f}€")
        print(f"TOTAL: {cart.total():.2f}€")

    def ask_option(self):
        return input("\nElige una opción: ")

    def ask_toy_id(self):
        return int(input("ID del juguete: "))

    def ask_quantity(self):
        return int(input("Cantidad: "))

    def show_message(self, message):
        print(f"\n{message}")
