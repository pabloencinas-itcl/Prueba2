# 🧸 Tienda de Juguetes (Python)

Aplicación de consola que simula una tienda de juguetes online: permite consultar
un catálogo, añadir productos a un carrito y finalizar la compra.

## Funcionalidades

1. Ver catálogo de juguetes disponibles (con precio y stock).
2. Añadir un juguete al carrito indicando cantidad (valida stock disponible).
3. Ver el contenido del carrito y el total a pagar.
4. Finalizar la compra: descuenta el stock y vacía el carrito.
5. Salir de la aplicación.

## Requisitos

- Python 3.8 o superior (no requiere librerías externas).

## Cómo ejecutarlo

```bash
python3 main.py
```

Y sigue el menú interactivo que aparece por consola.

## Posibles mejoras (fuera del alcance de este ejemplo)

- Persistencia en base de datos en lugar de una lista en memoria.
- Interfaz web (por ejemplo con Flask) reutilizando el mismo Modelo y
  Controlador, cambiando solo la Vista.
- Sistema de usuarios y autenticación.
- Pasarela de pago simulada.
