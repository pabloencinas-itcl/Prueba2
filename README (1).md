# 🧸 Tienda de Juguetes (Python)

Aplicación de consola que simula una tienda de juguetes online: permite consultar
un catálogo, añadir productos a un carrito y finalizar la compra.

Es un proyecto pequeño e intencionadamente simple, pensado como ejemplo de
arquitectura de software, no como una tienda real (no hay base de datos,
persistencia, pagos, etc.).

## Patrón de arquitectura: MVC (Modelo-Vista-Controlador)

Se ha elegido **MVC** en lugar de una arquitectura en capas (n-tier). Aunque
ambos separan responsabilidades, MVC lo hace organizando el código en torno
a **tres roles que colaboran entre sí de forma directa** (no en una cadena
lineal de capas superpuestas), lo cual encaja mejor en aplicaciones pequeñas
con interacción de usuario:

- **Modelo (`models.py`)**: contiene los datos y las reglas de negocio.
  - `Toy`: representa un juguete.
  - `ToyRepository`: gestiona el catálogo de juguetes (altas, consultas, stock).
  - `CartItem` / `ShoppingCart`: gestionan el carrito de la compra.
  - No sabe nada de cómo se muestran los datos ni de cómo se piden al usuario.

- **Vista (`view.py`)**: contiene la clase `ConsoleView`, responsable
  únicamente de **mostrar información por pantalla y leer la entrada del
  usuario**. No contiene lógica de negocio ni decide qué hacer con los datos.

- **Controlador (`controller.py`)**: contiene `StoreController`, que
  **coordina** el Modelo y la Vista. Interpreta las acciones del usuario
  (recogidas por la Vista), las aplica sobre el Modelo, y decide qué debe
  mostrar la Vista a continuación.

- **`main.py`**: punto de entrada. Simplemente crea el controlador y arranca
  la aplicación.

```
┌────────────┐      usa       ┌──────────────────┐      usa      ┌────────────┐
│   Vista    │◄──────────────►│    Controlador    │◄─────────────►│   Modelo   │
│ (view.py)  │                │ (controller.py)   │                │ (models.py)│
└────────────┘                └──────────────────┘                └────────────┘
                                        ▲
                                        │
                                   ┌─────────┐
                                   │ main.py │
                                   └─────────┘
```

Esta separación permite, por ejemplo, sustituir `ConsoleView` por una interfaz
web o gráfica sin tocar la lógica de negocio del Modelo, o cambiar cómo se
almacenan los juguetes (`ToyRepository`) sin tocar la Vista ni el Controlador.

## Estructura del proyecto

```
tienda_juguetes/
├── models.py       # Modelo: Toy, ToyRepository, ShoppingCart, CartItem
├── view.py         # Vista: ConsoleView (entrada/salida por consola)
├── controller.py   # Controlador: StoreController (flujo de la app)
├── main.py         # Punto de entrada
└── README.md
```

Deliberadamente el proyecto se mantiene con **pocos archivos y funciones**:
cada clase tiene una responsabilidad clara y un número reducido de métodos,
evitando la sobre-ingeniería para un ejemplo didáctico.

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
