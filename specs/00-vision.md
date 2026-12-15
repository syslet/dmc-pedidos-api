# DistriAndes · Visión del sistema de pedidos

DistriAndes S.A.C. es una distribuidora mayorista de consumo masivo con sede en Lima. Atiende a unas 1 200 bodegas y minimarkets de Lima y Arequipa desde 2 almacenes.

## Dolores del negocio

1. Los vendedores toman pedidos en WhatsApp y Excel; el 8 % se digita con errores de código o precio.
2. Se venden productos sin stock porque el inventario se actualiza una vez al día.
3. Se despacha a clientes con deuda vencida porque nadie revisa la línea de crédito antes de confirmar.

## Qué construimos en el módulo

Una API REST, `pedidos-api`, que crece en 5 sesiones:

| Sesión | Lo que gana el sistema |
|---|---|
| 1 | Esqueleto en capas, salud del servicio (HU-01) y catálogo de productos (HU-02) |
| 2 | Inventario por almacén (stock físico, reservado y disponible) y clientes con línea de crédito |
| 3 | Pedidos: crear, confirmar y anular, con validación de crédito, reserva de stock y descuentos |
| 4 | Integración y saneamiento de un módulo legado de facturación |
| 5 | Limpieza profunda, documentación viva y devoluciones |

## Entidades del dominio

- **Producto**: SKU (formato `AAA-000`), nombre, categoría, unidad de venta, precio en soles, activo.
- **Almacén**: código, ciudad.
- **Stock**: producto + almacén, cantidad física y reservada.
- **Cliente**: RUC, razón social, segmento, línea de crédito, deuda vencida.
- **Pedido**: cliente, líneas (producto, cantidad, precio), estado, total.
