# Decisiones arquitectónicas

Registro corto de decisiones que no conviene redescubrir.

| Decisión | Motivo |
|---|---|
| [TRL-VPN · V2](arquitectura-v2.md) conserva la V1 y reutiliza el túnel para una ruta de host | Separar acceso web, selección del tráfico de administración, autorización de red e identidad SSH. Mantener la consola de rescate y evitar ampliar el piloto a la subred. |
| Nexus usa IP fija `.220` | Identidad estable del servidor local |
| Replicant usa `.200` | Identidad estable del host físico |
| Aliases locales sin servidor DNS | Replicant resuelve `nexus → 192.168.18.220` y `replicant → 192.168.18.200` mediante `hosts`; no se añade infraestructura DNS |
| Docker como estándar | Mantener limpio el host Ubuntu |
| GitHub como source of truth | Reproducibilidad e histórico |
| Datos y secretos fuera de Git | Seguridad y separación de responsabilidades |
| UFW restringe SSH a LAN | Reducir superficie de exposición |
| No usar Portainer/Webmin/Cockpit por defecto | Evitar complejidad innecesaria |
| Ramas por cambio lógico | Facilitar revisión y mantener `main` estable |
| MkDocs es la fuente documental canónica | `mkdocs.yml`, `docs/` y sus recursos definen contenido, estructura y presentación |
| HTML/PDF son artefactos derivados | Deben sincronizarse mediante un proceso reproducible; nunca prevalecen sobre MkDocs |
| Nexus sirve una imagen estática Nginx | `Dockerfile`, Compose y CI comparten build MkDocs estricto; el despliegue requiere reconstrucción |
| Validación por entorno | Git, prueba local, Nexus y producción son estados distintos y no se extrapolan |
| Dependencias documentales fijadas | Python/Node, MkDocs, Mermaid y Playwright se resuelven desde lockfiles versionados |
| Huella SHA-256 para portables | Evita timestamps variables y permite demostrar sincronía inequívoca con las fuentes |
| PDF tratado como binario | `.gitattributes` anula `diff=astextplain` y conversiones CRLF de Git para Windows |
| Rutas portables únicas | HTML y PDF viven exclusivamente en `docs/downloads/` |
| App Launch usa puerto `80` en Nexus | Permite `http://nexus/` sin puerto explícito; `8080` queda libre |
| App Launch selecciona catálogo al desplegar | Una presentación común y un único `apps.json` activo por host evitan filtrar enlaces internos |
| Checkouts no equivalen a servicios | CV sigue siendo solo checkout; Control Red solo se considera desplegado por su Compose versionado y su demo read-only validado en `192.168.18.220:8084` |
| Fichas técnicas derivadas por aplicación | Cada aplicación tiene HTML/PDF generado desde su Markdown canónico |
| Salones AV liga `8081` a la IP LAN | `192.168.18.220:8081:80` evita publicar el servicio en todas las interfaces y queda versionado desde `8c0bc08` |
| App Launch es navegación, no runtime | Una tarjeta puede apuntar a servicios locales o remotos sin trasladar su ejecución al host del launchpad |
| Consumos Cupra usa Cloud Run | La cadena canónica es GitHub → Cloud Build → Artifact Registry → Cloud Run; DigitalOcean y Nexus no son su producción |
| CV usa Firebase Hosting | La producción observada pertenece al proyecto `replicant-lab`; el Cloud Run placeholder no es producción |

| Cloudflare Tunnel saliente para servicios Nexus | Un único Tunnel `replicant-launch` publica Launch, Salones, Docs, Pádel, Red, Cartera y los dos entornos CryptoWallet sin abrir puertos entrantes en el router |
| Cloudflare Access + Google por hostname | El Tunnel solo transporta tráfico; cada hostname tiene aplicación y política `Allow` independientes, sin `Bypass`; Cartera añade OIDC interno y PIN |
| Authentik opcional | Se reserva para necesidades futuras de identidad independiente o políticas complejas; no añade contenedores ahora |
| Nexus y DigitalOcean no se sustituyen | Nexus publica Lab/demos; el VPS conserva producción 24×7 y el Launch duplicado no se retira sin auditoría |

## CryptoWallet V1.0 · 08/10/2026

| Decisión | Motivo |
|---|---|
| Producción privada CryptoWallet en Nexus | Entorno aprobado del artefacto; no trasladar a DigitalOcean por una regla genérica |
| Orígenes CryptoWallet solo localhost 8516/8517 | Acceso externo protegido sin exponer puerto directo en LAN |
| Producción, previa real y demo sintética independientes | Pruebas ficticias sin efecto en cartera real; no sincronización implícita |
| Apertura inmutable + confirmaciones nuevas | Conservar cierres aceptados, FIFO y trazabilidad |
| Recuperación de código compatible sin sobrescribir datos | No perder operaciones posteriores a la copia de aceptación |
| Importación funcional CSV/Excel en V2 | Pantalla de consulta no equivale a importación operativa |
| Manual funcional en repositorio privado | Infra público sin información financiera, datos ni ubicaciones de backups |


## CryptoWallet V1.5 y copias remotas · 09/10/2026

| Decisión | Motivo |
|---|---|
| PIN interno persistente y privacidad inicial ON | 24 horas de desbloqueo con caducidad absoluta, revocación y privacidad restaurada al volver a entrar |
| Estado inicial de Google, histórico: preparado pero OFF | La primera publicación no podía afirmar operativo un cliente sin credenciales ni pruebas reales |
| Google interno activo y cierre manual aceptado | Raúl confirmó en incógnito Google → PIN → cartera; Access permanece independiente y las variantes no probadas se declaran como límite |
| Copia financiera completa y coherente | Capturar todas las bases/componentes bajo bloqueo coordinado; verificar antes de escribir y restaurar el conjunto entero |
| Seguridad respaldada separadamente | No descargar secretos junto a finanzas ni revivir sesiones al recuperar datos |
| Réplica Drive como servicio independiente | Reutilizar copias finalizadas de varias apps con rclone; no acoplarlas al login de CryptoWallet ni reabrir V1.5 |
| Retención remota y cifrado por definir en otro encargo | Evitar propagar borrados; clave recuperable fuera de Nexus y ensayo de restauración remota antes de aceptación |

## Criterio aplicado en la auditoría documental · 31/10/2026

La ficha técnica de la web y el índice de fuentes se mantienen en infraestructura; arquitectura operativa privada, identidad, comercial y campañas permanecen en el repositorio privado de negocio. Se aplica la separación existente, sin adoptar una arquitectura nueva ni crear una aprobación comercial. Código, CI, main y runtime conservan evidencias independientes.
