# Historias de usuario · Sesión 1

## HU-01 · Salud del servicio (ejercicio en conjunto)

Como responsable de operaciones quiero saber si la API está viva y qué versión corre, para monitorearla.

- `GET /api/v1/health` responde 200 con `{"estado": "ok", "servicio": "pedidos-api", "version": "0.1.0"}`.

```gherkin
Escenario: CA-01.1 El servicio responde su estado
  Cuando consulto GET /api/v1/health
  Entonces recibo 200, estado "ok", servicio "pedidos-api" y una versión con formato semver

Escenario: CA-01.2 La documentación está publicada
  Cuando consulto GET /docs
  Entonces recibo 200
```

## HU-02 · Catálogo de productos (práctica individual)

Como vendedor quiero consultar el catálogo con precios vigentes para tomar pedidos sin errores.

Reglas de negocio:

- **RN-02.1** Por defecto solo se listan productos activos. Con `incluir_inactivos=true` se listan todos.
- **RN-02.2** El filtro `categoria` no distingue mayúsculas ni espacios al inicio o final.
- **RN-02.3** La lista se ordena por nombre, sin distinguir mayúsculas.
- **RN-02.4** El SKU tiene el formato `AAA-000` (3 letras mayúsculas, guion, 3 dígitos).

Contrato de un producto:

```json
{"sku": "BEB-001", "nombre": "Agua mineral sin gas 625 ml", "categoria": "bebidas",
 "unidad": "paquete x 15", "precio": "18.50", "activo": true}
```

```gherkin
Escenario: CA-02.1 Listar el catálogo activo
  Cuando consulto GET /api/v1/productos
  Entonces recibo 7 productos activos ordenados por nombre

Escenario: CA-02.2 Filtrar por categoría
  Cuando consulto GET /api/v1/productos?categoria=BEBIDAS
  Entonces recibo 3 productos, todos de la categoría "bebidas"

Escenario: CA-02.3 Incluir inactivos
  Cuando consulto GET /api/v1/productos?incluir_inactivos=true
  Entonces recibo 8 productos

Escenario: CA-02.4 Detalle de un producto
  Cuando consulto GET /api/v1/productos/BEB-001
  Entonces recibo 200 y el precio "18.50"

Escenario: CA-02.5 Producto inexistente
  Cuando consulto GET /api/v1/productos/BEB-999
  Entonces recibo 404 con detail "Producto BEB-999 no encontrado"

Escenario: CA-02.6 SKU con formato inválido
  Cuando consulto GET /api/v1/productos/beb-1
  Entonces recibo 422
```
