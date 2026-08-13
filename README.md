# 🧸 Tienda de Juguetes (Python) — v3

Misma funcionalidad que las versiones anteriores (catálogo, carrito y
compra), pero organizada con una arquitectura distinta, pensada para que
el núcleo de negocio no dependa de detalles como "es una consola" o "los
datos están en una lista en memoria".

Sigue siendo un proyecto de consola sin dependencias externas.

## Funcionalidades

1. Ver catálogo de juguetes.
2. Añadir un juguete al carrito (validando stock).
3. Ver el carrito y el total.
4. Finalizar la compra (descuenta stock y vacía el carrito).
5. Salir.

## Estructura del proyecto

```
tienda_juguetes_v3/
├── contracts.py     # Lo que el negocio necesita del mundo exterior, sin decir cómo se cumple
├── core.py          # La lógica de negocio en sí (Toy, CartLine, ShopService)
├── memory_store.py  # Una forma concreta de guardar los juguetes (en memoria)
├── console_io.py    # Una forma concreta de hablar con el usuario (por consola)
├── main.py          # Aquí se decide qué piezas concretas se usan y se arranca la app
└── README.md
```

## Sobre el diseño

Como en la versión anterior, no se indica aquí explícitamente qué patrón de
arquitectura se ha seguido. Esta vez el patrón no está a nivel de una
clase concreta, sino en **cómo están relacionados los archivos entre sí**:
qué depende de qué, y en qué dirección.

Algunas preguntas que te pueden ayudar a investigarlo:

- Abre `core.py`. ¿Importa algo de `memory_store.py` o de `console_io.py`?
  ¿De qué depende entonces `ShopService` para hacer su trabajo?
- Abre `contracts.py`. ¿Qué tienen en común `InventoryAccess` y
  `OutputChannel`? ¿Quién los usa y quién los implementa?
- Compara `memory_store.py` y `console_io.py`. Si mañana quisieras cambiar
  el almacenamiento en memoria por uno en un fichero, o la consola por una
  interfaz web, ¿cuántas líneas de `core.py` tendrías que tocar?
- Mira `main.py`. ¿Qué hace que no hace ningún otro archivo del proyecto?

Si al responder esas preguntas ves que hay una "zona" del proyecto que no
sabe nada del resto y que todo lo demás gira a su alrededor, vas por el
buen camino.

## Requisitos

- Python 3.8 o superior (sin librerías externas).

## Cómo ejecutarlo

```bash
python3 main.py
```
