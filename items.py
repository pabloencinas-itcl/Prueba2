class PurchasableItem:
    """Algo que se puede meter en el carrito: tiene precio, descripción y un juguete de origen."""

    def get_price(self):
        raise NotImplementedError

    def get_description(self):
        raise NotImplementedError

    def get_base_toy(self):
        raise NotImplementedError


class Toy(PurchasableItem):
    def __init__(self, id, name, base_price, category, stock):
        self.id = id
        self.name = name
        self.base_price = base_price
        self.category = category
        self.stock = stock

    def get_price(self):
        return self.base_price

    def get_description(self):
        return self.name

    def get_base_toy(self):
        return self

    def __str__(self):
        return f"[{self.id}] {self.name} ({self.category}) - {self.base_price:.2f}€ (Stock: {self.stock})"


class ItemAddon(PurchasableItem):
    """
    Producto/servicio adicional que se aplica sobre otro PurchasableItem
    (un juguete, o ya con otro extra encima), sumando su coste y ampliando
    la descripción sin tocar el objeto original.
    """

    EXTRA_NAME = "Extra"
    EXTRA_PRICE = 0.0

    def __init__(self, item):
        self._item = item

    def get_price(self):
        return self._item.get_price() + self.EXTRA_PRICE

    def get_description(self):
        return f"{self._item.get_description()} + {self.EXTRA_NAME}"

    def get_base_toy(self):
        return self._item.get_base_toy()


class GiftWrapAddon(ItemAddon):
    EXTRA_NAME = "Envoltorio de regalo"
    EXTRA_PRICE = 2.50


class PersonalizationAddon(ItemAddon):
    EXTRA_NAME = "Grabado personalizado"
    EXTRA_PRICE = 4.00


class ExtendedWarrantyAddon(ItemAddon):
    EXTRA_NAME = "Garantía extendida (2 años)"
    EXTRA_PRICE = 5.99


class BatteryPackAddon(ItemAddon):
    EXTRA_NAME = "Pack de pilas incluido"
    EXTRA_PRICE = 1.99
