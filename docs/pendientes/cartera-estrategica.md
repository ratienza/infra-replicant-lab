# Pendientes · Cartera Estratégica

## Estado

La publicación privada está completada y validada: Cartera se mantiene operativa en Nexus, responde por LAN y su hostname público está protegido por Cloudflare Access, Google OIDC interno y PIN de seis cifras. SQLite, migraciones y datos financieros permanecen íntegros y privados.

No existe un pendiente bloqueante específico de publicación, OIDC o PIN de Cartera v2.4.0. La cobertura de referencias de compañías sigue siendo parcial y explícita.

## Límites permanentes

- La URL LAN y la URL pública son rutas distintas; Cloudflare protege únicamente el hostname externo.
- La SQLite no se expone por ninguna ruta y no se almacena en Git.
- El alcance de Cartera comprende su aplicación y su ficha en el catálogo privado de Nexus.
- La configuración sensible y las rutas privadas no se documentan.

## Pendientes posteriores a v2.4.0

- Ampliar cobertura de composiciones y series oficiales con adquisiciones verificadas por ISIN y controles de faltantes. La inferencia no sustituye datos contables reales.
- El borrador de fase 1 se muestra como simulación; esta entrega no confirma ni ejecuta operaciones.
- El temporizador autónomo diario de Indexa está activo como unidad de usuario en Nexus. Queda el seguimiento de disponibilidad de la API oficial.
- Vigilar cambios en el esquema de la API oficial de Indexa sin permitir fallback silencioso a proveedores externos. Ver [contrato vigente](../aplicaciones/cartera-estrategica.md).
