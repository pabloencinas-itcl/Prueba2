from abc import ABC, abstractmethod


class InventoryAccess(ABC):
    """
    Todo lo que el negocio necesita saber para consultar y modificar
    los juguetes disponibles, sin especificar de dónde vienen los datos
    ni cómo se guardan.
    """

    @abstractmethod
    def list_toys(self):
        ...

    @abstractmethod
    def find_toy(self, toy_id):
        ...

    @abstractmethod
    def decrease_stock(self, toy_id, quantity):
        ...


class OutputChannel(ABC):
    """
    Todo lo que el negocio necesita para comunicar resultados hacia
    fuera, sin especificar si eso es una consola, una web o una app.
    """

    @abstractmethod
    def show_catalog(self, toys):
        ...

    @abstractmethod
    def show_cart(self, lines, total):
        ...

    @abstractmethod
    def show_message(self, message):
        ...
