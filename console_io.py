from contracts import OutputChannel


class ConsoleIO(OutputChannel):
    """
    Una forma concreta de cumplir con OutputChannel: muestra todo por
    consola. Podría sustituirse por una versión web o de escritorio
    sin que core.py tuviera que cambiar ni una línea.

    También añade los métodos necesarios para leer la entrada del
    usuario (esto no forma parte de OutputChannel porque el negocio
    no necesita saber cómo se pide esa información).
    """

    def show_catalog(self, toys):
        print("\n--- Catálogo ---")
        for toy in toys:
            print(f"[{toy.id}] {toy.name} - {toy.price:.2f}€ (Stock: {toy.stock})")

    def show_cart(self, lines, total):
        print("\n--- Tu carrito ---")
        if not lines:
            print("El carrito está vacío.")
            return
        for line in lines:
            print(f"{line.toy.name} x{line.quantity} = {line.subtotal:.2f}€")
        print(f"TOTAL: {total:.2f}€")

    def show_message(self, message):
        print(f"\n{message}")

    def ask_option(self):
        return input("\nElige una opción: ")

    def ask_toy_id(self):
        return int(input("ID del juguete: "))

    def ask_quantity(self):
        return int(input("Cantidad: "))
