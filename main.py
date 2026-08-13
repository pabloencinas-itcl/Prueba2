from memory_store import InMemoryInventory
from console_io import ConsoleIO
from core import ShopService


def main():
    # Aquí, y solo aquí, se decide qué implementaciones concretas usar.
    # ShopService no sabe si el inventario es en memoria o en una base
    # de datos, ni si la salida es una consola o cualquier otra cosa.
    inventory = InMemoryInventory()
    io = ConsoleIO()
    service = ShopService(inventory, io)

    while True:
        print("\n===== TIENDA DE JUGUETES =====")
        print("1. Ver catálogo")
        print("2. Añadir al carrito")
        print("3. Ver carrito")
        print("4. Finalizar compra")
        print("5. Salir")

        option = io.ask_option()
        if option == "1":
            service.show_catalog()
        elif option == "2":
            service.show_catalog()
            toy_id = io.ask_toy_id()
            quantity = io.ask_quantity()
            service.add_to_cart(toy_id, quantity)
        elif option == "3":
            service.show_cart()
        elif option == "4":
            service.checkout()
        elif option == "5":
            io.show_message("¡Gracias por tu visita!")
            break
        else:
            io.show_message("Opción no válida.")


if __name__ == "__main__":
    main()
