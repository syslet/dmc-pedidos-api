# Historias de usuario · Sesión 2

Almacenes: `LIM` (Lima) y `AQP` (Arequipa), en `data/almacenes.json`. Stock inicial en
`data/stock_seed.json` y clientes en `data/clientes_seed.json`.

## HU-03 · Stock de un producto por almacén (ejercicio en conjunto)

Como vendedor quiero ver cuánto stock disponible hay de un producto en cada almacén, para no
prometer lo que no tenemos.

`GET /api/v1/stock/{sku}`

Reglas de negocio:

- **RN-03.1** `disponible = fisico - reservado`. Nunca es negativo: si el dato viene mal, se muestra 0.
- **RN-03.2** La respuesta trae siempre los 2 almacenes, ordenados por código. Un almacén sin
  registro para ese producto aparece con físico, reservado y disponible en 0.
- **RN-03.3** `disponible_total` es la suma de los disponibles.
- **RN-03.4** El SKU debe existir en el catálogo (activo o inactivo) y respetar el formato `AAA-000`.

Contrato:

```json
{"sku": "BEB-001", "disponible_total": 130,
 "almacenes": [{"almacen": "AQP", "fisico": 40, "reservado": 10, "disponible": 30},
               {"almacen": "LIM", "fisico": 120, "reservado": 20, "disponible": 100}]}
```

```gherkin
Escenario: CA-03.1 Stock en los dos almacenes
  Cuando consulto GET /api/v1/stock/BEB-001
  Entonces recibo 200, AQP con disponible 30, LIM con disponible 100 y disponible_total 130

Escenario: CA-03.2 Producto sin stock en un almacén
  Cuando consulto GET /api/v1/stock/CUI-001
  Entonces AQP aparece con fisico 0, reservado 0 y disponible 0, y disponible_total es 25

Escenario: CA-03.3 Reservado mayor que el físico
  Cuando consulto GET /api/v1/stock/BEB-002
  Entonces LIM aparece con disponible 0, no negativo

Escenario: CA-03.4 Producto inexistente
  Cuando consulto GET /api/v1/stock/BEB-999
  Entonces recibo 404 con detail "Producto BEB-999 no encontrado"

Escenario: CA-03.5 SKU con formato inválido
  Cuando consulto GET /api/v1/stock/beb-1
  Entonces recibo 422
```

## HU-04 · Reservar stock (ejercicio en conjunto)

Como vendedor quiero reservar stock de un almacén al tomar un pedido, para que nadie más
venda esas unidades.

`POST /api/v1/reservas` con `{"sku": "BEB-001", "almacen": "LIM", "cantidad": 30}`

Reglas de negocio:

- **RN-04.1** La cantidad es un entero mayor que 0. Si no, 422.
- **RN-04.2** Solo se reserva si `cantidad <= disponible` en ese almacén. Si no, 409 con el detail
  `"Stock insuficiente de BEB-001 en LIM: disponible 100, solicitado 150"`.
- **RN-04.3** Reservar suma la cantidad a `reservado`; el físico no cambia.
- **RN-04.4** No se reservan productos inactivos: 409 con el detail `"Producto ABA-003 inactivo"`.
- **RN-04.5** Producto o almacén inexistente: 404 (`"Producto BEB-999 no encontrado"`,
  `"Almacén CUS no encontrado"`).

Contrato de respuesta (201):

```json
{"sku": "BEB-001", "almacen": "LIM", "cantidad": 30, "disponible_restante": 70}
```

```gherkin
Escenario: CA-04.1 Reserva exitosa
  Cuando reservo 30 de BEB-001 en LIM
  Entonces recibo 201 con disponible_restante 70
  Y GET /api/v1/stock/BEB-001 muestra LIM con reservado 50 y disponible 70

Escenario: CA-04.2 Stock insuficiente
  Cuando reservo 150 de BEB-001 en LIM
  Entonces recibo 409 con detail "Stock insuficiente de BEB-001 en LIM: disponible 100, solicitado 150"
  Y el stock no cambia

Escenario: CA-04.3 Reservar exactamente lo disponible
  Cuando reservo 30 de BEB-001 en AQP
  Entonces recibo 201 con disponible_restante 0

Escenario: CA-04.4 Producto inactivo
  Cuando reservo 5 de ABA-003 en LIM
  Entonces recibo 409 con detail "Producto ABA-003 inactivo"

Escenario: CA-04.5 Almacén inexistente
  Cuando reservo 5 de BEB-001 en CUS
  Entonces recibo 404 con detail "Almacén CUS no encontrado"

Escenario: CA-04.6 Cantidad inválida
  Cuando reservo 0 o -5 unidades
  Entonces recibo 422
```

## Almacenamiento en SQLite (ejercicio en conjunto)

- **RN-AL.1** El stock puede guardarse en memoria o en SQLite. Se elige con la variable de
  entorno `PEDIDOS_ALMACENAMIENTO` (`memoria` por defecto, o `sqlite`).
- **RN-AL.2** La base SQLite vive en `var/pedidos.db` (fuera de `data/` y fuera de git) y se
  carga desde `data/stock_seed.json` la primera vez.
- **RN-AL.3** Los servicios no cambian: la versión SQLite cumple el mismo `Protocol`. Las dos
  implementaciones pasan los mismos tests de contrato.

## HU-05 · Clientes con línea de crédito (práctica individual)

Como analista de créditos quiero ver la situación de crédito de un cliente, para saber si
puede comprar al crédito antes de confirmar un pedido.

`GET /api/v1/clientes/{ruc}`

Reglas de negocio:

- **RN-05.1** `credito_disponible = linea_credito - credito_usado`, mínimo 0.
- **RN-05.2** `puede_comprar` es verdadero solo si `deuda_vencida` es 0 y `credito_disponible` es
  mayor que 0.
- **RN-05.3** El RUC tiene 11 dígitos y empieza con 10 o 20. Si no, 422.
- **RN-05.4** Cliente inexistente: 404 con `"Cliente 20999999999 no encontrado"`.

Contrato:

```json
{"ruc": "20512345678", "razon_social": "Bodega Doña Rosa E.I.R.L.", "segmento": "BODEGA",
 "linea_credito": "5000.00", "credito_usado": "3200.00", "deuda_vencida": "0.00",
 "credito_disponible": "1800.00", "puede_comprar": true}
```

```gherkin
Escenario: CA-05.1 Cliente al día con crédito
  Cuando consulto GET /api/v1/clientes/20512345678
  Entonces recibo credito_disponible "1800.00" y puede_comprar true

Escenario: CA-05.2 Cliente con deuda vencida
  Cuando consulto GET /api/v1/clientes/20498765432
  Entonces recibo deuda_vencida "350.00" y puede_comprar false

Escenario: CA-05.3 Línea agotada
  Cuando consulto GET /api/v1/clientes/10456789123
  Entonces recibo credito_disponible "0.00" y puede_comprar false

Escenario: CA-05.4 Cliente inexistente
  Cuando consulto GET /api/v1/clientes/20999999999
  Entonces recibo 404 con detail "Cliente 20999999999 no encontrado"

Escenario: CA-05.5 RUC inválido
  Cuando consulto con "2051234567" (10 dígitos) o "30512345678"
  Entonces recibo 422
```
