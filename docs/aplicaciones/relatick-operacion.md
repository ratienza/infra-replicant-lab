# RELATICK · Manuales y operación

## Pendientes al 1 de diciembre de 2026

- **RELATICK-SH.** Recoger el acta de la instalación local Windows/WSL2 y el kit de entrega. La réplica tiene su propio mecanismo de copias. Su aceptación operativa sigue el ENC-024. [Encargos y criterios](relatick.md#pendientes-al-1-de-diciembre-de-2026).
- **Mailpit.** Raúl autorizó mantener el acceso actual durante las demos. Queda acordar cuándo restituir la restricción una vez terminen.
- **SoporteSH.** La comprobación externa vio la pantalla de inicio de sesión propia. Queda confirmar la política de acceso exterior de la réplica con el titular.

[Ficha de la aplicación](relatick.md) · [Entrar en RELATICK](https://relatick.thereplicantlab.com/)

## Manuales beta

Los cuatro PDF de v1.0 BETA se consultan con acceso al repositorio privado. Los enlaces apuntan a la revisión de la demo congelada.

| Manual | Contenido |
|---|---|
| [Usuario](https://github.com/ratienza/RELATICK-CLAUDE/blob/demo-v1.0-beta/docs/manuals/Relatick_Manual_Usuario_v1.0-BETA.pdf) | Entrada, portal, Mis tickets, alta, respuesta, confirmación y reapertura. |
| [Personal IT](https://github.com/ratienza/RELATICK-CLAUDE/blob/demo-v1.0-beta/docs/manuals/Relatick_Manual_Personal_IT_v1.0-BETA.pdf) | Kanban, ficha, estados, alta en nombre de otra persona, avisos y estadísticas. |
| [Administrador](https://github.com/ratienza/RELATICK-CLAUDE/blob/demo-v1.0-beta/docs/manuals/Relatick_Manual_Administrador_v1.0-BETA.pdf) | Parametrización, accesos, supervisión, reportes y Foto del periodo. |
| [Técnico](https://github.com/ratienza/RELATICK-CLAUDE/blob/demo-v1.0-beta/docs/manuals/Relatick_Manual_Tecnico_v1.0-BETA.pdf) | Arquitectura, datos, despliegue, copias y resolución de incidencias operativas. |

## Arquitectura en Nexus

```mermaid
flowchart TD
    U["Navegador · acceso HTTPS"] --> A["Cloudflare Access"]
    A --> T["Cloudflare Tunnel"]
    T --> W["RELATICK · Next.js en Docker"]
    W --> D["PostgreSQL · volumen persistente"]
    W --> F["Archivos · volumen persistente"]
    W --> M["Mailpit · SMTP y buzón local"]
```

| Servicio | Uso |
|---|---|
| `app` | Next.js standalone, acciones del servidor, autenticación, permisos y correo. Origen Nexus en `8088`. |
| `db` | PostgreSQL en la red interna de Docker, con volumen dedicado. |
| `mailpit` | Captura SMTP. Interfaz `8089` en LAN y loopback, con datos persistentes. |
| `tools` | Perfil de ejecución puntual para migraciones y tareas autorizadas. |

## Actualizar y verificar

1. Identificar la revisión autorizada. La demo está congelada en `demo-v1.0-beta`. Cualquier actualización de ese entorno requiere una orden de cambio.
2. Usar el procedimiento versionado `scripts/deploy-pruebas.sh` desde el proyecto RELATICK. Confirmar la copia de PostgreSQL antes de las migraciones. El script construye desde el contenido del commit, transfiere imágenes y despliega en Nexus.
3. Revisar la imagen activa y la salud de los contenedores. Validar el acceso exterior y el flujo funcional con cuentas de prueba. Consultar Mailpit desde la red local.
4. Para una incidencia de despliegue, revisar la copia y la revisión anterior antes de usar el procedimiento de recuperación. Una restauración de base recupera el punto de la copia.

La receta general de Docker del manual técnico sirve como referencia de arquitectura. En Nexus se aplica el procedimiento del repositorio. Mailpit conserva el histórico y sus enlaces dentro de la red local. El correo de producción se configura y valida por separado.

## Historial de revisiones

El [informe privado ENC-012](https://github.com/ratienza/RELATICK-CLAUDE/blob/main/docs/encargos/ENC-012.md) registra el despliegue desde `main` en `d65dde6`, la migración `20261126000000_ticket_codes` y la validación funcional con cuentas clon. Documenta el alcance de cada comprobación y mantiene la trazabilidad frente a la beta.

[ENC-019b](https://github.com/ratienza/RELATICK-CLAUDE/blob/main/docs/encargos/ENC-019b.md) acredita el despliegue de `1add8a6` el 27/11 y 172 pruebas automatizadas. [ENC-023](https://github.com/ratienza/RELATICK-CLAUDE/blob/645ce0822/docs/encargos/ENC-023.md) registra la congelación de esa revisión para demostraciones en Nexus.
