# RELATICK-CLAUDE

Plataforma de soporte para organizaciones con varias sedes, departamentos y servicios configurables. Centraliza incidencias, trabajo por zona, supervisión, estadísticas e informes.

## Accesos

[Entrar en RELATICK](https://relatick.thereplicantlab.com/) · [Manuales y operación](relatick-operacion.md) · [Ficha HTML](../downloads/apps/relatick.html) · [Nexus](../hosts/nexus.md)

| Campo | Valor |
|---|---|
| Desarrollo | Claude Code · [ratienza/RELATICK-CLAUDE](https://github.com/ratienza/RELATICK-CLAUDE) |
| Aplicación | TypeScript, Next.js 16, React 19 y Node.js 24 |
| Datos | PostgreSQL 18 y Prisma 7 |
| Despliegue | Docker Compose en Nexus |
| Identidad | Cloudflare Access en el acceso exterior y gestión de sesiones y permisos dentro de RELATICK |
| Correo en Nexus | SMTP a Mailpit con buzón persistente y acceso local |
| Manuales | Edición v1.0 BETA, cuatro perfiles |
| Demo de Nexus | `demo-v1.0-beta` · `1add8a6` · congelada el 28/11/2026 |
| Desarrollo para SH | [Relatick-SH](https://github.com/ratienza/RELATICK-SH) · repositorio y entorno propios |

## Qué puede hacer cada perfil

| Perfil | Recorrido |
|---|---|
| Usuario | Abrir incidencias, responder a IT, consultar el historial, confirmar la resolución y reabrir dentro del plazo configurado. |
| Personal IT | Trabajar en el kanban, registrar cambios y resolver tickets. Puede abrir incidencias en nombre del usuario y registrar su canal de origen. |
| Supervisión | Consultar carga, bloqueos, confirmaciones y actividad por equipo o zona según permisos. |
| Administración | Configurar organización, sedes, departamentos, servicios, dominios, usuarios, roles y alcance. Acceder a Supervisión, Reportes, CSV y Foto del periodo. |

## Ciclo de una incidencia

```mermaid
flowchart TD
    R[Recibido] --> C[En curso]
    C --> E[Esperando respuesta]
    E --> C
    C --> B[Bloqueado]
    B --> C
    C --> S[Resuelto]
    S -->|Confirmación| F[Cerrado]
    S -->|Reapertura en plazo| C
```

El diagrama resume el camino habitual. La ficha registra acciones y conversaciones. Los cambios disponibles dependen del estado y los permisos. Si vence el plazo de reapertura, el manual describe la apertura de un nuevo ticket enlazado.

## Alcance de la demo congelada

La demo reúne códigos por organización o sede, búsquedas en el portal y el kanban, tablas filtrables, ausencias, delegaciones, encuestas de satisfacción, reaperturas, supervisión y reportes por sede y horario. Los reportes ofrecen CSV y Foto del periodo imprimible según permisos. Mailpit captura el correo de prueba de la Cadena Demo.

[ENC-019b](https://github.com/ratienza/RELATICK-CLAUDE/blob/main/docs/encargos/ENC-019b.md) acredita el despliegue. [ENC-023](https://github.com/ratienza/RELATICK-CLAUDE/blob/645ce0822/docs/encargos/ENC-023.md) registra la congelación y el traspaso de la línea de producción a Relatick-SH. Los commits posteriores requieren su propio recibo de despliegue. [RELATICK-WORK](https://github.com/ratienza/RELATICK-WORK) conserva una línea de desarrollo independiente.
