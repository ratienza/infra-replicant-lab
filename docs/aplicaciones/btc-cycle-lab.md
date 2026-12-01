# CiclosBTC

## Pendientes al 1 de diciembre de 2026

- **Copias.** El adaptador de Backups Lab sigue registrado, con la programación desactivada. La última copia verificada es del 8 de noviembre, anterior al traslado al servicio independiente. Queda adaptar la captura al volumen vigente, verificar una restauración aislada y programar la copia con el alcance validado. [Backups Lab](backups-lab.md#pendientes-al-1-de-diciembre-de-2026).
- **Asesor Anthropic.** El origen responde con datos al día y `ai:false`. Queda decidir si se habilita y, en ese caso, validar la función.
- **DigitalOcean.** Queda verificar su revisión publicada por separado. El corte en Nexus y la redirección de la ruta anterior están cerrados. [Publicación del enlace Nexus](https://github.com/ratienza/Apps_Lauch/pull/37).

Laboratorio de análisis de ciclos de Bitcoin. Reúne reloj de ciclo, proyecciones, hitos, simulador, comparación de ciclos, patrones y estacionalidad de BTC/USD.

| Campo | Valor |
|---|---|
| Fuente | [ratienza/ciclosbtc](https://github.com/ratienza/ciclosbtc) · repositorio privado |
| Versión del proyecto | MVP 1.1.0 según el README versionado |
| Stack | Node.js, HTML, CSS y JavaScript |
| Acceso Nexus | [CiclosBTC · HTTPS protegido](https://ciclos.thereplicantlab.com/) |
| Acceso DigitalOcean | [CiclosBTC en el catálogo público](https://app.raulatienza.com/btc-cycle-lab/) |

## Accesos

[Launch Nexus](https://launch.thereplicantlab.com/) abre el servicio dedicado. La ruta anterior bajo Launch redirige al dominio nuevo. El acceso HTTPS usa Google, la lista de usuarios autorizados de Launch y la validación del token en el túnel. La entrada de DigitalOcean conserva su enlace propio.

| Componente Nexus | Estado |
|---|---|
| Origen de Cloudflare | `http://127.0.0.1:8092` |
| Proyecto Compose | `/opt/apps/ciclosbtc/runtime/compose.yml` |
| Aplicación | `ciclosbtc-app` · imagen `ciclosbtc:1.1.0-25aca09` · Node.js `8080/tcp` en la red privada `ciclosbtc_default` |
| Gateway | `ciclosbtc-gateway` · Nginx · sirve inicio, estado, consultas de Claude y salud |
| Persistencia | Volumen Docker `ciclosbtc-data` montado en `/app/data` |
| Copia previa | `runtime/backups/pre-separacion-*.tar.gz` · archivo comprobado antes de iniciar la nueva instancia |

Se verificaron la página autenticada, el estado del origen y el acceso anónimo a la pantalla de autenticación. La prueba de publicación no generó consultas de pago a Claude. La revisión exacta de DigitalOcean se comprueba por separado.

## Datos y operación

- Kraken y Coinbase aportan los cierres BTC/USD. El precio intradía se presenta por separado. La aplicación distingue huecos, cierres y precio reciente en `/healthz`.
- El simulador compara escenarios. La demo local usa sus propios datos y permite reproducir una invalidación de escenario.
- El servidor registra su estado en `data/state.json` en la instalación de referencia. El [runbook versionado](https://github.com/ratienza/ciclosbtc/blob/main/DEPLOY_CODEX.md) incluye copia del estado, salud y actualización. La cobertura efectiva de Backups Lab se comprueba en su ficha operativa.

## Ayuda con Claude

La función «Pregunta a Claude» prepara preguntas con el contexto visible del panel. La demo local permite copiarlas. Para responder en la propia aplicación, el servidor requiere una clave configurada.

[README y pruebas](https://github.com/ratienza/ciclosbtc/blob/main/README.md) · [Ficha HTML](../downloads/apps/btc-cycle-lab.html) · [Ficha PDF](../downloads/apps/btc-cycle-lab.pdf)
