# Pendientes · Nexus

**Revisión del 1 de diciembre de 2026.** Queda definir y ensayar la recuperación integral del host, incluida la reprovisión de las configuraciones que se custodian fuera de Git. Backups Lab v1.1.10 tiene ocho programaciones activas y conserva evidencia de copia diaria de Moon Capital y la demo de RELATICK. La prioridad de cobertura es CiclosBTC tras el traslado. [Estado de copias](../aplicaciones/backups-lab.md#pendientes-al-1-de-diciembre-de-2026) · [Backlog V2](backups-drive.md).

Queda confirmar la política de acceso externo de la réplica de RELATICK-SH. La excepción temporal de Mailpit se revisará al terminar las demos. [Operación de RELATICK](../aplicaciones/relatick-operacion.md#pendientes-al-1-de-diciembre-de-2026).

## TRL-VPN · 11 de diciembre de 2026

La [V2](../arquitectura-v2.md) tiene transporte probado desde Terminal. Falta verificar la identidad del servidor, autorizar la clave del Mac, validar ambos alias y probar el acceso del ejecutor real. Revisar el segundo factor, la revocación, las sesiones de macOS y la continuidad web. Cerrar solo con las [evidencias de publicación](../operacion/trl-vpn-nexus.md) y el [registro del piloto](../cambios/2026-12-11.md).

## Checkouts

- Inventariar y gestionar los checkouts que son solo copias de consulta.
- Mantener explícito `Checkout ≠ Runtime`; el CV en Nexus no es un despliegue.

## Cloudflare Tunnel y recuperación

- Mantener y probar Cloudflare Access + Google para el tráfico externo, conservando LAN sin cambios.
- Definir monitorización, alertas y prueba controlada de recuperación del servicio `cloudflared`.
- Revisar periódicamente las identidades autorizadas y confirmar que no aparezcan políticas `Bypass`.
- Decidir qué servicios de Nexus se publicarán y no crear rutas/hostnames sin encargo específico.
