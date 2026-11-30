# CiclosBTC

Laboratorio de análisis de ciclos de Bitcoin. Reúne reloj de ciclo, proyecciones, hitos, simulador, comparación de ciclos, patrones y estacionalidad de BTC/USD.

| Campo | Valor |
|---|---|
| Fuente | [ratienza/ciclosbtc](https://github.com/ratienza/ciclosbtc) · repositorio privado |
| Versión del proyecto | MVP 1.1.0 según el README versionado |
| Stack | Node.js, HTML, CSS y JavaScript |
| Acceso Nexus | [CiclosBTC en Launch](https://launch.thereplicantlab.com/btc-cycle-lab/) |
| Acceso DigitalOcean | [CiclosBTC en el catálogo público](https://app.raulatienza.com/btc-cycle-lab/) |

## Accesos

Los dos catálogos [versionados en Launch](https://github.com/ratienza/Apps_Lauch/tree/ab0abfd141c6ae730bdef8e83a5085273afdaa7b/catalogs) incluyen la aplicación. Nexus usa una ruta bajo el hostname de Launch y DigitalOcean usa su propio portal. Ambas rutas respondieron HTTP 200 el 30/11/2026. En Nexus, el contenedor `ciclosbtc:1.1.0-25aca09` expone `8080/tcp` en la red Docker y el proxy de Launch sirve `/btc-cycle-lab/`. El estado de la integración Claude y la revisión exacta en DigitalOcean quedan por verificar.

## Datos y operación

- Kraken y Coinbase aportan los cierres BTC/USD. El precio intradía se presenta por separado. La aplicación distingue huecos, cierres y precio reciente en `/healthz`.
- El simulador compara escenarios. La demo local usa sus propios datos y permite reproducir una invalidación de escenario.
- El servidor registra su estado en `data/state.json` en la instalación de referencia. El [runbook versionado](https://github.com/ratienza/ciclosbtc/blob/main/DEPLOY_CODEX.md) incluye copia del estado, salud y actualización. La cobertura efectiva de Backups Lab se comprueba en su ficha operativa.

## Ayuda con Claude

La función «Pregunta a Claude» prepara preguntas con el contexto visible del panel. La demo local permite copiarlas. Para responder en la propia aplicación, el servidor requiere una clave configurada.

[README y pruebas](https://github.com/ratienza/ciclosbtc/blob/main/README.md) · [Ficha HTML](../downloads/apps/btc-cycle-lab.html) · [Ficha PDF](../downloads/apps/btc-cycle-lab.pdf)
