# 🧸 Tienda de Juguetes (Python) — v2

Versión elaborada de la tienda de juguetes: además del catálogo y el
carrito, ahora cada juguete se puede personalizar con **extras opcionales**
(envoltorio de regalo, grabado, garantía extendida, pack de pilas) que se
pueden combinar libremente y afectan al precio y a la descripción final del
producto.

<<<<<<< HEAD
Sigue siendo un proyecto de consola, sin base de datos ni dependencias
externas, pensado como ejercicio de diseño de software.

## Funcionalidades

1. Ver catálogo de juguetes (con categoría, precio y stock).
2. Añadir un juguete al carrito, eligiendo cantidad y, opcionalmente, uno o
   varios extras que se van sumando sobre el propio juguete.
3. Ver el carrito, con el precio final de cada línea (juguete + extras).
4. Finalizar la compra: se descuenta el stock del juguete correspondiente
   (aunque en el carrito aparezca "envuelto" con sus extras) y se vacía el
   carrito.
5. Salir.

## Estructura del proyecto

```
tienda_juguetes_v2/
├── items.py       # Qué es un juguete y qué son los extras que se le pueden añadir
├── catalog.py      # Gestión del conjunto de juguetes disponibles
├── cart.py         # Carrito de la compra
├── store_app.py    # Flujo de la aplicación (menú de consola)
├── main.py         # Punto de entrada
└── README.md
```

## Sobre el diseño

A propósito, en este README no se indica qué patrón de diseño concreto sigue
la relación entre `Toy` y los distintos `*Addon` en `items.py`. Los nombres
de archivos y clases son deliberadamente "de negocio" (juguetes, extras,
catálogo...) y no delatan el patrón.
=======
## Funcionalidades
>>>>>>> 4fe8b6a51c7702aa70d23b846803936d7819ab01

Si quieres identificarlo, fíjate especialmente en `items.py`:

- Qué interfaz comparten `Toy` y `ItemAddon`.
- Qué guarda `ItemAddon` en su constructor y qué hace con ello en
  `get_price()` / `get_description()`.
- Qué pasa si aplicas dos extras seguidos sobre el mismo juguete (mira
  `store_app.py`, en `_add_to_cart`, cómo se reasigna la variable `item` en
  cada vuelta del bucle).

Eso debería ser suficiente para reconocer el patrón sin que lo diga el
nombre de ningún archivo.

## Requisitos

- Python 3.8 o superior (sin librerías externas).

## Cómo ejecutarlo

```bash
python3 main.py
```
