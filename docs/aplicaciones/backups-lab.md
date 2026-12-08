# Aplicación · Backups Lab

## Cobertura pendiente · SweepTick

No se ha acreditado un alcance de copia ni restauración para SweepTick. La [ficha de la demo](sweeptick.md#pendientes-antes-de-usar-la-demo-desatendida) registra el alta pendiente y la prueba de recuperación.

## Pendientes al 1 de diciembre de 2026

En Nexus, v1.1.10 muestra 13 entradas registradas y ocho programaciones activas. Moon Capital y `relatick-pruebas` tienen copia verificada del 1 de diciembre a las 03:00 (hora peninsular).

- **Prioridad operativa.** La copia automática de CiclosBTC está desactivada. Validar el adaptador contra el volumen nuevo del microservicio, obtener una copia verificada y ensayar la recuperación aislada antes de programarla. [CiclosBTC](btc-cycle-lab.md#pendientes-al-1-de-diciembre-de-2026).
- **Cobertura.** La evidencia de la demo de RELATICK corresponde a `relatick-pruebas`. Documentar por separado la recuperación con el mecanismo propio de la réplica SH.
- **V2.** Siguen abiertos la restauración in situ, fuentes externas, cifrado/custodia, informes, reintentos y recuperación integral de Nexus. [Backlog V2](../pendientes/backups-drive.md).

## Estado observado · 30/11/2026

El checkout de Nexus está en [`d2fb62a`](https://github.com/ratienza/backups-lab/commit/d2fb62a97) y los contenedores sirven imágenes locales. El historial incorpora el alta auditada desde el descubrimiento, el tratamiento de checkouts auxiliares y los nuevos horarios desactivados por defecto. La detección de una app, su alta y una copia con recuperación verificada son estados distintos. La cobertura y los horarios efectivos se consultan en el [panel privado](https://backups.thereplicantlab.com/).

## Historial · v1.1.3

Versión correctiva 1.1.3, 15/10/2026. Fusionada, publicada y verificada técnicamente; no se atribuye una aceptación humana nueva. Repositorio [ratienza/backups-lab](https://github.com/ratienza/backups-lab), [release v1.1.3](https://github.com/ratienza/backups-lab/releases/tag/v1.1.3), PR funcional [#31](https://github.com/ratienza/backups-lab/pull/31) y evidencia [#32](https://github.com/ratienza/backups-lab/pull/32). Runtime/tag `1e7acbef8235faeb43ac8f7eeb07a70b24927abd`; sello documental posterior `d59a6fc803f741cb983b82ae0233ac66d754f2d7`. Las versiones anteriores permanecen históricas e inmutables.

## v1.1.3 · Compatibilidad con aplicaciones en evolución

El fallo `método nativo cambiado` de CryptoWallet no era una incompatibilidad funcional: el adaptador exigía el hash completo de `backup_service.py`. v1.1.3 lo sustituye por contratos versionados y huellas separadas de captura y recuperación. Cambios normales de datos o código reutilizan evidencia; un cambio relevante fuerza recuperación completa; una incompatibilidad bloquea solo esa aplicación y conserva última válida, Drive y el resto de la cola.

CryptoWallet usa `cryptowallet-managed-snapshot-v1`: persistencia efectiva, `flock` compartido, backup SQLite, JSON/CSV/Markdown clasificado, exclusión de seguridad y recuperación funcional con la imagen efectiva de procedencia confiable. Backups Lab no importa ni ejecuta el módulo cambiante al capturar. Control Red valida por AST su interfaz estable y Backups Lab sirve el HTML recuperado sin importar el código de la aplicación. Dashboard/Aplicaciones distinguen `operativa`, `validando` y `bloqueada`, con causa, fecha, última válida y último fallo.

Las copias `cryptowallet-production-20261015T204445Z-5e1536e853` y `control-red-production-20261015T204445Z-fd94925fcb` quedaron verificadas tras subida inmutable, comprobación remota con descarga, manifiestos iguales y recuperación funcional aislada. Los originales no se montaron; CryptoWallet mantuvo el mismo conjunto gestionado, cinco SQLite lógicamente idénticas y 28 archivos restantes con hashes idénticos. [Contrato de compatibilidad](https://github.com/ratienza/backups-lab/blob/main/docs/compatibility-contracts.md) y [recibo publicado](https://github.com/ratienza/backups-lab/blob/main/artifacts/v1.1.3/published/release-receipt.json).

## v1.1.2 · Fichas de descubrimiento y visibilidad

Aplicaciones conserva la cuadrícula compacta aceptada. Solo candidatas independientes pendientes llevan «NUEVA CANDIDATA» y cuentan en Dashboard; ruta, estado y acciones permanecen visibles y el detalle técnico queda plegado. Los siete orígenes vinculados aparecen al final en «Carpetas vinculadas (7)», cerrada por defecto, identifican su aplicación y no participan como aplicaciones independientes en contadores o copias.

«Ignorar esta carpeta» corresponde a candidatas pendientes y «Ocultar del descubrimiento» a orígenes vinculados. Las dos acciones son persistentes y reversibles; si falta acceso, conservan la intención, ofrecen autorización y continúan después. Ocultar no borra carpetas de Nexus ni modifica vínculos, adaptadores, cobertura, horarios, retención, copias o historial. Redescubrir conserva lo oculto y no duplica filas.

La comprobación publicada fue de solo lectura: 20 capturas de cinco vistas más 4 de vinculadas desplegadas, claro/oscuro y 1440/390, sin mutaciones, errores ni desbordamiento. Observación de cierre a las 22:53 CEST: 55 registros, cero trabajos activos, programación global ON, seis horarios ON, retención ON 7/4/12/3, Facility detenida, previews excluidas, BL-002 y Restore V2. No se ejecutaron copias, purgas o restauraciones productivas.

Runtime privado en Nexus, puerto LAN **8087**.

## v1.1.1 · Descubrimiento e incorporación segura

Descubrimiento guarda candidatas fuera del catálogo operativo y conserva primera detección, última comprobación, clasificación y decisiones de ignorar, reincorporar o vincular. Repetir la búsqueda no duplica filas ni reabre decisiones. El aviso del Dashboard aparece solo si queda una candidata independiente pendiente y abre directamente su revisión.

Las seis rutas solicitadas quedaron resueltas: `Apps_Lauch` se vincula a Launch; `CV-Raul-IA-Estudio-Google-`, `ErasmusHomes` y `Pula` son repositorios sin persistencia operativa adicional; `cartera-estrategica` se vincula a Cartera y mantiene la base Windows fuera; `backups-lab` es independiente. Cinco checkouts versionados adicionales de Cartera y Replicant Lab se vincularon expresamente, sin contarlos como aplicaciones nuevas. Resultado final: 11 carpetas clasificadas y 0 pendientes.

Backups Lab se incorporó como novena aplicación mediante un backup SQLite consistente de su estado operativo. OAuth, clave de operador, temporales, staging, recuperaciones, rollbacks y socket quedan excluidos. La primera copia `backups-lab-production-20261012T152703Z-471491a9ab` completó subida inmutable, comprobación remota, descarga, manifiesto SHA-256 `4272723b255d6f684d09b6e616cd7c44fe5d822885d2a68072e0b79e1baf65e5` y recuperación funcional en una API aislada. Solo entonces quedó diaria a las 05:00 Europe/Madrid.

El cierre preserva 55 copias, BL-002, programación global ON, retención ON con política 7/4/12/3, seis aplicaciones ON05 y tres OFF05. Facility continúa completamente detenida, preview y Cartera Windows fuera y Restore en V2. La publicación verificó 20 layouts reales y no repitió OAuth, lotes anteriores, borrados ni restauraciones productivas.

## v1.1.0 · Copias manuales y controles finales

«Copiar seleccionadas» y «Copiar todas» vuelven a completar el recorrido real. Si falta autorización, la aplicación conserva la selección o la intención de copiar todas, explica lo que falta y permite autorizar sin abandonar Aplicaciones; después continúa con la revisión protegida. La confirmación ejecuta exactamente las aplicaciones revisadas, con `request_id` estable y guardas contra doble clic o reintentos duplicados. «Todas» incluye las ocho admitidas, activas o inactivas, y excluye previews.

La comprobación publicada ejecutó dos lotes reales autorizados: `manual-6fca8984d688de47f781c95ee3344411` para Control Red, 1/1 verificada y recuperada; y `manual-a17f628f32b43a65faac19734addf205` para todas las admitidas, 8/8 verificadas y recuperadas, cero previews y una sola copia efectiva en ejecución. Los resultados aparecen en Copias. Al cierre había 52 registros y ningún trabajo activo.

El Dashboard muestra ON/OFF informativo por aplicación desde el mismo `operational_state` de Aplicaciones y aclara que no es el horario. En cada grupo, las aplicaciones en ejecución aparecen primero y «Aplicaciones detenidas» después, sin duplicados. La política permite editar diarias, semanales, mensuales y anuales; guardar exige autorización, persiste los valores y recalcula la previsualización, pero no ejecuta limpieza ni cambia el ON/OFF. Política observada y persistida tras reiniciar la API: 7/4/12/3.

## Corrección v1.0.1 · Configuración y controles globales

Configuración → Origen y descubrimiento muestra las carpetas guardadas, inicialmente `/opt/apps` (sin `$`). Añadir, editar y quitar → Guardar carpetas persiste la lista; Buscar nuevas aplicaciones reconcilia carpetas inmediatas de Nexus con aplicaciones, rutas vinculadas, exclusiones y decisiones persistentes. No sigue symlinks. Rutas inválidas, de sistema o no accesibles muestran causas concretas. Se admite una lista vacía para suspender el descubrimiento. NEW no activa ni copia; las previews siguen excluidas. Guardar o buscar no modifica adaptadores existentes, sus orígenes, horarios, exclusiones ni historial.

Cada aplicación tiene fuentes propias. Aplicaciones → Ver aplicación/Ver pendiente muestra las rutas efectivas del contrato; Cartera y Reserva usan `/opt/data`, Launch `/home/raul/app-launch`, Facility los volúmenes `docker-volume:facility-fac001_pg` y `docker-volume:facility-fac001_minio`. Descubrimiento no es el origen global de las copias ni amplía su cobertura.

Programación global ON/OFF requiere acceso autorizado y persiste separadamente de «Copias automáticas» por aplicación. OFF pausa reservas y ejecución automática pendiente; no cancela una copia ya iniciada y las manuales siguen disponibles. Conserva horarios y preferencias. ON reanuda solo las habilitadas desde ese instante, sin ejecutar copias inmediatas ni recuperar horas vencidas durante la pausa. La interfaz muestra su número. Seis aplicaciones habilitadas y tres deshabilitadas se preservan, sin modificar sus horas.

Retención ON/OFF de Configuración y Retención comparte estado real y confirmación. ON abre revisión de la política guardada y alcance de nueve aplicaciones sin previews; exige acceso autorizado y casilla explícita. Cancelar no activa. OFF detiene futuras ejecuciones, no una operación manual ya aceptada. En la observación de cierre v1.1.1 ya estaba ON y se mantuvo ON: este encargo no la activó, pausó ni aplicó manualmente. La última copia válida y las copias protegidas se conservan siempre.

Junto al campo de operaciones se muestra **Pista: raemda**. Es exclusivamente el recordatorio aprobado; no se utiliza como clave, no cambia la credencial ni revela su valor. Restore permanece diferido a V2.0.

## Acceso y seguridad

Aplicación: [HTTPS](https://backups.thereplicantlab.com/) y [LAN](http://192.168.18.220:8087/). Documentación canónica: [Replicant Lab](https://docs.thereplicantlab.com/aplicaciones/backups-lab/), [Nexus LAN](http://192.168.18.220:8082/aplicaciones/backups-lab/).

HTTPS exige Cloudflare Access existente y, además, autorización de operaciones propia de Backups Lab. Configuración → Autorizar operaciones con la clave conocida. La pista recordatoria no es una credencial y nunca se usa como clave. No introducir ni guardar claves en chat, Git, capturas o logs.

Configuración → Establecer o cambiar mi clave → descargar la herramienta privada → abrir Establecer clave.cmd → elegir/confirmar una clave propia en la ventana enmascarada. SSH usa el alias autenticado nexus y stdin, escritura atómica con permisos 0600 y comprobación de la API; cambiarla invalida las sesiones anteriores. [Procedimiento privado completo](https://github.com/ratienza/backups-lab/blob/main/docs/operator-access-private.md).

La interfaz muestra Acceso autorizado o causa y solución concretas: clave incorrecta401, origen rechazado403, configuración ausente/inválida503 o conexión fallida. Sesión firmada HttpOnly/SameSiteStrict de 8 horas, Secure en HTTPS, conservada en recarga/pantallas. La clave verdadera permanece privada en Nexus; no se exportó ni restableció para cerrar. El navegador HTTPS autorizado, previsualización real de ocho y persistencia tras recarga quedaron comprobados el 12/10/2026. No se cambió Cloudflare ni OAuth.

## Aplicaciones, cobertura y controles

Nueve aptas dentro de contratos verificados, no nueve respaldos integrales de todos los datos. El panel muestra Cobertura de las copias antes del gráfico, alcance, exclusiones y captura→Drive→recuperación aislada; sin porcentajes inventados. Datos, secretos y temporales permanecen fuera de Git.

| Aplicación | Alcance respaldado | Fuera del alcance |
|---|---|---|
| Backups Lab | SQLite de inventario, historial, horarios, retención y evidencias | OAuth, clave de operador, temporales/staging, recuperaciones, rollbacks y socket |
| Launch | Publicación estática activa, recursos y configuración no secreta | Credenciales, sesiones y datos externos |
| Salones AV | Páginas y recursos publicados | localStorage/estado del navegador |
| Control Red | Demo publicada de solo lectura | Inventarios/dispositivos externos; sin escaneo de red |
| Replicant Lab | Fuentes, 13 PDF revisados en Nexus, reconstrucción MkDocs | Git, builds, credenciales y datos externos |
| CryptoWallet producción | Estado nativo, bases, operaciones, catálogo y ajustes no secretos bajo bloqueos | Seguridad/PIN/OAuth/sesiones/cachés y fuentes externas no persistidas |
| Cartera Nexus | Base efectiva SQLite y evidencias Indexa | Base Windows, seguridad/PIN/OIDC/credenciales |
| Reserva Pistas | Tareas, sincronización y auditoría con bloqueos compartidos | Credenciales, SSH, Telegram, procesos; no ejecuta reservas |
| Facility | PostgreSQL y objetos/buckets MinIO de servicios detenidos | IAM, identidades, proveedores, credenciales/sesiones; cobertura parcial, reprovisión necesaria |

Previews excluidas de nuevas copias, horarios y retención, con historial conservado. Facility está en «Aplicaciones detenidas», cuenta en Copiar todas y puede configurar copias sin arrancar sus diez contenedores originales. Candidatas pendientes sin adaptador validado no son seleccionables, tienen causa y siguiente acción y conservan historial. Validar una candidata requiere su propio alcance autorizado y recorrido Drive.

Copiar una, seleccionadas o todas las aptas → autorizar en contexto si falta acceso → revisar incluidos/excluidos → cancelar o confirmar. El cierre v1.1.0 ejecutó los dos lotes reales descritos arriba; no ejecutó purgas. Los lotes comparten cola global de una ejecución y reserva/idempotencia en SQLite; cada aplicación tiene resultado independiente. El favicon caja fuerte, enlace Ver en Drive a la raíz configurada y menú móvil de cinco vistas reutilizan la identidad corporativa aprobada. Escape, foco y320px sin desbordamiento comprobados.

«Copias automáticas» significa programación ON/OFF y no arranca la aplicación. OFF conserva copia manual e historial. Configurar horario es accesible sin horario o en OFF; ON sin horario abre días/hora; Guardar y activar requiere autorización explícita y horario válido. Aptitud/cliente OAuth propio verificado son requisitos; el estado operativo detenido no bloquea el horario.

El11/10 se aplicó una sola vez la autorización inicial de las ocho diariamente05:00 Europe/Madrid, sustituyendo Launch03:00. El arranque/deploy/discovery no reaplica valores. Al cierre v1.1.1 hay seis ON05 y tres OFF05: Control Red, Facility y Salones conservan OFF con05 guardada; no se reactivan. Backups Lab propuso05 y solo se activó tras su validación completa. Reservas programadas app+instanteUTC únicas, incluidas aun con motor ocupado, cola pendiente durable tras restart y ejecución de una en una. Un cambio posterior cancela slots que ya no corresponden. Hora de primavera inexistente → primer minuto válido; hora repetida → primera ocurrencia. Recupera como máximo la última vencida en 24 horas, nunca anterior a activación. Próxima copia usa el mínimo real de las incluidas activas.

## Arquitectura y recuperación V1

Navegador React/Vite → Nginx → API FastAPI. SQLite persiste catálogo, horarios, reservas, eventos y diario de operaciones. Planificador reserva slots; trabajador global de una ejecución coordina copias, recuperación y retención. Captura consistente mediante adaptadores de archivos/SQLite/métodos nativos. Ayudante fijo en socket Unix con permisos 0600 valida UID y contratos; API no tiene socket Docker. rclone con cliente OAuth propio y raíz aprobada: subida inmutable → comprobación remota → descarga a directorio nuevo → manifiesto/conjunto/SHA256 iguales → lectores nativos/HTTP aislado. Solo esta evidencia permite aptitud; no se amplía por ocultar avisos.

Copias → Detalle → resultado de recuperación o Probar recuperación aislada cuando no esté ya verificada. Ensayo en directorio independiente: no sobrescribe producción, no reintegra secretos excluidos. El historial anterior de ocho recorridos Drive se reutiliza; las ocho últimas copias válidas observadas también tienen recuperación verificada. Evidencia y límites en [contratos](https://github.com/ratienza/backups-lab/blob/main/docs/operational-contracts.md), [matriz](https://github.com/ratienza/backups-lab/blob/main/docs/operational-matrix.md) y [recibo fechado](https://github.com/ratienza/backups-lab/blob/main/artifacts/v1-release/runtime-before.json). Repetir solo si cambia el contrato/método o la evidencia resulta insuficiente.

La sustitución de originales y rollback de aplicaciones fueron diferidos expresamente a v2.0 por Raúl el 11/10, no desplazados para ocultar un incumplimiento. En V1 no hay acciones operativas y API/ayudante rechazan preparación/confirmación/rollback (409). Código, 16 variantes de clones, diarios y snapshots se conservan. [Backlog V2.0](../pendientes/backups-drive.md) y [procedimiento futuro](https://github.com/ratienza/backups-lab/blob/main/docs/operational-lifecycle.md). El rollback de publicación de Backups Lab, descrito abajo, sí pertenece a V1.

## Retención e historial

Automática **ON en la observación de cierre**, independiente de horarios y sin que este encargo cambiara ese estado. Política editable guardada: 7 diarias / 4 semanales / 12 mensuales / 3 anuales por aplicación, unión sin duplicar IDs. Conserva siempre última válida aun OFF/antigua fuera de bandas, BL-002, referencias de aptitud y registros usados en restauración. Excluye previews, objetos ajenos, originales y copias nativas fuera de gestión. Guardar parámetros no limpia ni cambia ON/OFF. Aplicación manual exige acceso, casilla, hash del inventario e ID estable; revalida antes de borrar. En v1.1.0 no se aplicó retención ni se ejecutaron borrados de verificación.

- Fallo manual randomUUID: en HTTP sin contexto seguro la función no existía; falló antes delPOST y no reservó operación. Corregido con generador central getRandomValues, confirmación, useRef contra doble envío e ID estable tras error/respuesta perdida. Restauración/rollback tienen IDs de servidor.
- Automática retention-auto-20261011: 11/10/2026 20:20:01UTC =22:20:01Madrid, succeeded, eliminó dos antiguas de Cartera y Launch. Auditoría remota de solo lectura confirmó ausencia; no se atribuye identidad a los cambios ON/OFF/ON.
- Manual retention-91413a6646a6d87e72ad5a68130d5213:20:53:13UTC del 11/10, succeeded, cero eliminaciones.
- Manual retention-81a56f35ed64306375f4ba48dfbcc160: iniciada22:02:21UTC del 11/10 =00:02:21Madrid del 12/10, ya running al comenzar este cierre; terminó succeeded con ocho eliminaciones. No fue una prueba de este encargo ni se atribuye autoría sin evidencia. No ocultarla ni confundirla con las dos automáticas anteriores. Se pausó la automática al observar ON según la instrucción vigente; esa pausa no cancela una manual ya aceptada.

Historial durable completo, sin reintroducir copias ni borrar registros. Los contadores y nuevas operaciones normales pueden cambiar; consultar API/recibo fechado. El estado OFF citado en cierres anteriores es histórico; v1.1.0 encontró retención ON y la preservó, con cuatro operaciones históricas sin cambios durante la comprobación final.

## Despliegue, SHA y rollback

Release/tag v1.1.3; versiones anteriores históricas sin sobrescritura. VERSION, API/OpenAPI y paquete frontend 1.1.3. `/api/status` y labels OCI de API/web identifican el mismo SHA desplegado `1e7acbef8235faeb43ac8f7eeb07a70b24927abd`. CI de [#31](https://github.com/ratienza/backups-lab/actions/runs/38803798491), `main` y [#32](https://github.com/ratienza/backups-lab/actions/runs/38804981980) verde. No hubo migración destructiva ni repetición de OAuth.

Antes de desplegar: snapshots SQLite consistentes con permisos 0600 privados, imágenes/API/web/documentación anteriores etiquetadas y script privado de rollback. Rollback rechaza trabajo en curso, restaura solo código/imágenes y documentación; conserva historial actual y elecciones posteriores de horarios. No restaura aplicaciones originales ni borra Drive. El snapshot de DB es protección separada, no se restaura automáticamente. Seguir el recibo de publicación; no ejecutar rollback como prueba sobre producción.

## Verificación y continuidad

CI aplicable v1.1.3: 121 pruebas backend, build, recorridos controlados del frontend, Compose, imágenes y etiquetas. La validación cubre evolución normal, cambio relevante, bloqueo aislado, seguridad y todos los contratos. Dashboard y Aplicaciones se comprobaron en LAN; las dos copias cuyo mecanismo cambió se repitieron en real. Los demás recorridos Drive/recuperación se reutilizan porque su mecanismo no cambió. Horarios, retención, Facility, previews e historial quedaron preservados; ninguna clave aparece en evidencias o logs recientes.

Alcance correctivo v1.1.3 fusionado, desplegado y verificado técnicamente; la aceptación humana sigue siendo independiente. V2 solo backlog, sin implementación nueva. Informe diario por correo, log exportable, cifrado adicional, agentes externos, nuevos adaptadores y recuperación integral del host son propuestas anteriores pendientes de decisión/contrato, no se presentan como entregadas.

[Changelog v1.1.3](https://github.com/ratienza/backups-lab/blob/main/CHANGELOG.md) · [Recibo publicado](https://github.com/ratienza/backups-lab/tree/main/artifacts/v1.1.3/published) · [Backlog canónico V2.0](https://github.com/ratienza/backups-lab/blob/main/BACKLOG_V2.md) · [HANDOFF](https://github.com/ratienza/backups-lab/blob/main/HANDOFF.md).

## Revisión de vigencia · 31/10/2026

Se conserva **v1.1.3**. [Acta de identidad](https://github.com/ratienza/backups-lab/blob/main/docs/trl-brand-v1.0-20261030.md) acredita publicación de frontend el 30/10, PR #33, `6fc2cf4`, sin cambio de API. Main `470ce3e` añade refinamientos de última copia: fecha sin hora, amarillo delante y resultado solo con icono/tooltip. El commit final no acredita por sí mismo su despliegue. Nueve contratos declarados no equivalen a backup integral del host; no se ejecutaron copias, purgas ni restauraciones.
