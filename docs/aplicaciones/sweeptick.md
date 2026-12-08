# SweepTick · Auditoría técnica de la demo en Nexus

**6 de diciembre de 2026 · The Replicant Lab**

SweepTick es una demo interna para ensayar el flujo de trading BTC/USDC. **Es apta para seguir probando en papel. OKX demo es apta para sesiones supervisadas, con riesgo operativo alto para ejecución desatendida.** El punto más débil es comprobar que el estado de OKX y el diario local coinciden después de un corte, un llenado parcial o una parada.

## Accesos

[Abrir SweepTick](https://sweeptick.thereplicantlab.com/) · [Ficha técnica HTML](../downloads/apps/sweeptick.html) · [Ficha PDF](../downloads/apps/sweeptick.pdf)

## Despliegue e integración

| Elemento | Evidencia |
|---|---|
| Accesos | [SweepTick](https://sweeptick.thereplicantlab.com/) · [Launch Nexus](https://launch.thereplicantlab.com/) · [Docs TRL](https://docs.thereplicantlab.com/aplicaciones/sweeptick/) · [Business Hub](https://hub.thereplicantlab.com/05-productos/ecosistema-trl/) |
| Repositorio y revisión | [Repositorio privado](https://github.com/ratienza/sweeptick), rama `brief-01-backtest`, commit [`ee42b8a`](https://github.com/ratienza/sweeptick/commit/ee42b8a76f4ae68bbd6f89668f3f2ba732c5ae81), idéntico al checkout limpio de Nexus. `main` está en `fff2b75` y el [PR #1](https://github.com/ratienza/sweeptick/pull/1) sigue abierto. |
| Runtime | Python 3.12.3, CCXT 4.5.96 y SQLite. Panel Python en `8540/tcp`, dos procesos de bot, un listener de Telegram y vigilante de cron cada cinco minutos y al arranque. Código y datos operativos bajo `/home/raul/sweeptick`. |
| Papel | Consume datos públicos de OKX Europa. El simulador local usa su propio diario y no envía órdenes al exchange. |
| OKX demo | Cliente sandbox con cabecera simulada, comprobación al arranque y máximo configurado de 2× de apalancamiento y 0,1 BTC por orden ordinaria. La aplicación rechaza un entorno distinto de `demo` en la ejecución habitual y una clave con permiso de retirada declarado por la API. |
| Acceso | Desde Internet, las peticiones anónimas al panel, API y marca reciben `302` hacia Cloudflare Access. En LAN el panel y el favicon responden `200` por HTTP. La API de estado, parámetros y log devuelve `401` sin sesión del PIN, y el panel confirma que hay PIN configurado. No se verificaron la lista de cuentas autorizadas ni la validación del token de Access en el conector. |
| Secretos | `.env` fuera del repositorio y con modo `600`. No se consultaron sus valores. |
| Recuperación | No se encontró SweepTick entre los montajes de alcance de Backups Lab ni evidencia de restauración. El diario SQLite y el estado de control requieren un alcance explícito, copia consistente y prueba aislada. |

## Hallazgos y acciones prioritarias

| Prioridad | Hallazgo e impacto | Siguiente prueba o corrección |
|---|---|---|
| Alta | **Parada incompleta y reinicio durante una parada.** Panel y Telegram dejan una marca `STOP`. El bot sale del bucle sin cancelar órdenes demo, liquidar deuda o confirmar que las posiciones restantes tienen protección en OKX. El arranque del bot borra el marcador, lo que introduce una carrera con una parada concurrente. | Separar «bloquear nuevas entradas» de «detener tras conciliar». Conservar la parada durante cualquier arranque y mostrar órdenes, deuda y protección restantes al operador. |
| Alta | **Órdenes y diario pueden divergir.** Se guarda una operación pendiente antes de enviar la orden, pero el identificador de OKX solo queda persistido después de recibir respuesta. La recuperación parte del diario y no revisa toda la cuenta. Un rechazo, un timeout o un llenado entre consulta y cancelación pueden dejar operaciones pendientes sin salida o actividad externa sin reflejo local. Las entradas antiguas pueden volver a evaluarse tras una desconexión. | Persistir identificadores de cliente antes de operar, conciliar órdenes, ejecuciones y deuda al arrancar y tras respuestas ambiguas, y bloquear nuevas entradas con datos incompletos o caducados. Validar rechazos, parciales, reinicios y timeouts en una cuenta demo dedicada. |
| Alta | **Protección y contabilidad de cierres.** Una entrada puede llenarse antes de que el bot revise la vela y coloque la OCO. Si OKX la rechaza, el cierre depende del proceso y su conexión. El bucle duerme 20 s después de su trabajo, por lo que 20 s no es un límite de reacción. Una OCO activada se contabiliza como cierre sin confirmar primero el llenado completo de su orden hija. Las comisiones de salida se estiman con tarifas configuradas. | Confirmar órdenes hijas, parciales, comisiones y saldo final en OKX. Alertar si falta la OCO, suspender entradas y conservar supervisión de salida hasta conciliar. |
| Alta | **Escrituras con reintento ambiguo.** El cliente utiliza una política genérica de reintentos para ciertas operaciones que cambian estado, incluidas OCO, préstamo y devolución. El código de cortos puede actuar sobre toda la deuda BTC de la cuenta. | Reintentar escrituras solo tras comprobar el resultado previo, identificar cada operación, conciliar deuda y reservar una cuenta demo exclusiva para SweepTick. |
| Media | **Acceso LAN y auditoría de identidad.** `0.0.0.0:8540` habilita acceso HTTP desde la LAN. El origen acepta direcciones privadas, aplica PIN y toma un encabezado como nombre de auditoría sin validar el JWT en el código. Hay un bloqueo compartido por intentos y la sesión firmada caduca a medianoche. En HTTP la cookie carece del atributo `Secure`. | Si se mantiene el acceso remoto, restringir el origen al conector y verificar la audiencia de Access. Si se mantiene una vía LAN, usar HTTPS y restringirla a la red de administración. Mejorar sesión, límites de intentos y auditoría de identidad. |
| Media | **Publicación de datos a GitHub.** El bot trae una tarea existente que envía periódicamente a la rama privada `resultados` resúmenes y extractos de operaciones por modo. La auditoría no ejecutó la tarea. Los resultados remotos no sustituyen una copia recuperable. | Definir datos permitidos y retención, y desacoplar la publicación del bucle de supervisión de órdenes. |
| Media | **Recuperación y reproducibilidad.** Faltan una restauración demostrada, alertas de frescura y una lista cerrada de dependencias. El vigilante comprueba procesos y puede tardar varios minutos en relanzarlos. Un proceso activo puede estar bloqueado o atrasado. | Registrar latido y antigüedad de BTC/ETH por modo, aplicar dependencias fijadas y documentar recuperación de diarios, parámetros y estado operativo. |

## Validación realizada

- **97/97 pruebas** en una extracción limpia de `ee42b8a` en Nexus. Credenciales ausentes y conexiones externas bloqueadas en el proceso de pruebas, con loopback disponible para las pruebas del panel. El histórico de la rama `resultados` conserva un fallo anterior de recarga de parámetros. La ejecución actual pasó esa prueba.
- **Nexus, 19:56 CET aproximadamente.** Papel y demo estaban ejecutándose. `PRAGMA quick_check` devolvió `ok` para ambos diarios. Cada bot tenía procesada la vela de las 19:45 CET y las fuentes de BTC y ETH de ambos modos tenían datos de las 19:50. El diario demo estaba vacío y el de papel contenía una operación abierta.
- **Evidencias anteriores del mismo día.** Los informes locales de humo de demo y de OCO en ambos lados terminan en `ok`. Las pruebas de humo son históricas. Durante esta auditoría solo se hicieron solicitudes de lectura y pruebas aisladas. No se iniciaron órdenes, cierres ni cambios de parámetros.
- **Fiabilidad de la estrategia.** En el [informe H1b](https://github.com/ratienza/sweeptick/blob/ee42b8a76f4ae68bbd6f89668f3f2ba732c5ae81/docs/informes/H1b-veredicto-revision.md), ninguna de las cinco variantes alcanzó el criterio fijado. La mejor registró −0,08 R por operación y un 22 % de aciertos en 85 operaciones de validación. El informe usó BTC/USDT como aproximación a BTC/USDC y conservó intacto el tramo final de seis meses. Las pruebas de software y el rodaje en demo sirven para evaluar infraestructura y ejecución.

## Pendientes antes de usar la demo desatendida

1. Conciliar inicio, parada, rechazo, llenado parcial, timeout y desaparición de una OCO con el exchange.
2. Acreditar el recorrido autorizado de Cloudflare Access y la protección del origen, y resolver la exposición HTTP interna.
3. Medir un rodaje de al menos 24 h con frescura por modo, errores de API, reinicios y conciliación final.
4. Dar de alta un alcance para datos operativos en Backups Lab y probar una restauración aislada. Mantener el fichero de credenciales fuera de los artefactos ordinarios.

## Referencias

- [OKX Europa · requisitos de Demo Trading](https://www.okx.com/en-eu/help/api-faq).
- [Cloudflare · validación del JWT de Access](https://developers.cloudflare.com/cloudflare-one/access-controls/applications/http-apps/authorization-cookie/validating-json/).
- Código revisado en la misma revisión de Nexus: [panel](https://github.com/ratienza/sweeptick/blob/ee42b8a76f4ae68bbd6f89668f3f2ba732c5ae81/scripts/panel.py), [runner](https://github.com/ratienza/sweeptick/blob/ee42b8a76f4ae68bbd6f89668f3f2ba732c5ae81/scripts/bot.py), [broker](https://github.com/ratienza/sweeptick/blob/ee42b8a76f4ae68bbd6f89668f3f2ba732c5ae81/smcbot/live/okx_broker.py) y [cliente OKX](https://github.com/ratienza/sweeptick/blob/ee42b8a76f4ae68bbd6f89668f3f2ba732c5ae81/smcbot/live/exchange.py).
