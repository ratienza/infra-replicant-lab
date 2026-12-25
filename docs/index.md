# Replicant Lab

Manual vivo de la infraestructura local y cloud del laboratorio: qué existe, dónde se ejecuta, cómo se opera y qué queda pendiente.

!!! info "Objetivo"
    Mantener una visión única, entendible y versionada de **concepto, hosts, red, seguridad, Git, Docker y operación**. La documentación funcional de cada aplicación vive en su propio repositorio.

> Las versiones portables se descargan desde el icono **⬇ Descargas** de la cabecera, junto al selector claro/oscuro.

[Consultar los pendientes por aplicación al 1 de diciembre de 2026](pendientes/index.md).

**Arquitectura del laboratorio** · [V1 · Publicación web y acceso local](arquitectura.md) · [V2 · TRL-VPN y administración remota](arquitectura-v2.md)

[Configurar el Mac y Gateway](red/trl-vpn.md) · [Diagnosticar la conexión](operacion/trl-vpn-diagnostico.md) · [Validar SSH](operacion/trl-vpn-ssh.md) · [Publicar en Nexus](operacion/trl-vpn-nexus.md)

## Arquitectura de un vistazo

<div class="replicant-architecture" style="overflow-x:auto; margin:1rem 0;">
<svg viewBox="0 0 1100 470" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Arquitectura Replicant Lab" style="width:100%; min-width:760px; height:auto;">
  <defs>
    <marker id="arrow-index" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
      <path d="M0,0 L0,6 L9,3 z" fill="#667085"/>
    </marker>
  </defs>
  <style>
    .rb{fill:#fff;stroke:#52728d;stroke-width:2}.rt{font:700 20px sans-serif;fill:#173f65}.rs{font:14px sans-serif;fill:#475467}.rl{stroke:#667085;stroke-width:2;marker-end:url(#arrow-index)}
  </style>
  <rect x="35" y="35" width="210" height="90" rx="14" class="rb"/>
  <text x="140" y="70" text-anchor="middle" class="rt">Router O2</text>
  <text x="140" y="98" text-anchor="middle" class="rs">192.168.18.1 · GW / DHCP</text>
  <rect x="330" y="35" width="210" height="90" rx="14" class="rb"/>
  <text x="435" y="70" text-anchor="middle" class="rt">Linksys Mesh</text>
  <text x="435" y="98" text-anchor="middle" class="rs">Bridge · Wi-Fi / capa 2</text>
  <rect x="35" y="205" width="240" height="110" rx="14" class="rb"/>
  <text x="155" y="242" text-anchor="middle" class="rt">Replicant</text>
  <text x="155" y="270" text-anchor="middle" class="rs">Windows 11 Pro · 192.168.18.200</text>
  <text x="155" y="294" text-anchor="middle" class="rs">Hyper-V · puesto de trabajo</text>
  <rect x="360" y="205" width="240" height="110" rx="14" class="rb"/>
  <text x="480" y="242" text-anchor="middle" class="rt">Nexus</text>
  <text x="480" y="270" text-anchor="middle" class="rs">Ubuntu 24.04 · 192.168.18.220</text>
  <text x="480" y="294" text-anchor="middle" class="rs">Docker · Git · UFW</text>
  <rect x="790" y="35" width="245" height="90" rx="14" class="rb"/>
  <text x="912" y="70" text-anchor="middle" class="rt">GitHub</text>
  <text x="912" y="98" text-anchor="middle" class="rs">Código + configuración versionable</text>
  <rect x="790" y="205" width="245" height="110" rx="14" class="rb"/>
  <text x="912" y="242" text-anchor="middle" class="rt">DigitalOcean</text>
  <text x="912" y="270" text-anchor="middle" class="rs">app.raulatienza.com</text>
  <text x="912" y="294" text-anchor="middle" class="rs">Servicios públicos / 24×7</text>
  <rect x="360" y="380" width="240" height="70" rx="14" class="rb"/>
  <text x="480" y="410" text-anchor="middle" class="rt">Docker Apps</text>
  <text x="480" y="435" text-anchor="middle" class="rs">Apps privadas · Cartera · CryptoWallet</text>
  <line x1="245" y1="80" x2="330" y2="80" class="rl"/>
  <line x1="140" y1="125" x2="150" y2="205" class="rl"/>
  <line x1="275" y1="260" x2="360" y2="260" class="rl"/>
  <line x1="790" y1="105" x2="600" y2="225" class="rl"/>
  <line x1="912" y1="125" x2="912" y2="205" class="rl"/>
  <line x1="600" y1="260" x2="790" y2="260" class="rl"/>
  <line x1="480" y1="315" x2="480" y2="380" class="rl"/>
</svg>
</div>

> La portada usa **SVG nativo**, no Mermaid. Así evitamos que una incompatibilidad del parser pueda romper la vista principal.

## Flujo de despliegue y acceso externo

```mermaid
flowchart LR
    DEV["Desarrollo<br/>Replicant / AI Studio"] --> GH["GitHub<br/>fuente versionable"]
    GH --> CB["Cloud Build"] --> CR["Cloud Run"]
    GH --> FH["Firebase Hosting"]
    GH --> NX["Nexus<br/>Docker / Compose"]
    GH --> DO["DigitalOcean<br/>Nginx / servicios"]

    NX --> CFD["cloudflared"]
    CFD --> T["Cloudflare Tunnel"]
    T --> A["Cloudflare Access"]
    A --> G["Google IdP"]
    G --> A
    A --> UE["Usuario externo"]

    NX --> AL["App Launch<br/>navegación"]
    DO --> AL
    CR --> AL
    FH --> AL
```

Este gráfico separa dos ideas que antes aparecían mezcladas: **dónde se despliega una aplicación** y **cómo se accede externamente a Nexus**. Cloudflare no sustituye a Nexus, DigitalOcean, Cloud Run ni Firebase; actúa como capa de publicación y control de acceso para los servicios Nexus seleccionados.

## Principios

- **Minimalismo:** pocas piezas y cada una con una función clara.
- **Git como fuente de verdad:** código y configuración versionable viven en GitHub.
- **Separación:** Windows para trabajo interactivo; Ubuntu para servicios; cloud para disponibilidad pública/24x7.
- **Persistencia fuera de Git:** datos, secretos y backups no se mezclan con repositorios.
- **Seguridad práctica:** SSH por clave, UFW y puertos publicados de forma explícita.
- **Reproducibilidad:** un host debe poder reconstruirse sin depender de cambios manuales no documentados.
- **Separación:** `Checkout ≠ Runtime` y `Tarjeta App Launch ≠ Runtime local`.

## Estado actual

| Componente | Estado |
|---|---|
| Replicant | ✅ Operativo |
| Nexus | ✅ Operativo |
| SSH por clave | ✅ Operativo |
| UFW | ✅ Activo |
| Docker / Compose | ✅ Operativo |
| GitHub desde Nexus | ✅ Operativo |
| App Launch | ✅ LAN Nexus `80` + DigitalOcean; ✅ ruta externa Cloudflare para Nexus |
| Cloudflare Tunnel | ✅ [Inventario de hostnames y rutas](red/cloudflare-tunnel.md) · `replicant-launch` |
| Salones AV | ✅ Operativa en Nexus · `8081` · Git/Nexus reconciliados en `8c0bc08` |
| Replicant Lab en Nexus | ✅ Runtime Nginx estático validado · `8082` |
| Business Hub privado | ✅ [Abrir Hub](https://hub.thereplicantlab.com/) · Nexus `8091` en loopback · Google mediante Cloudflare Access |
| Reserva-Pistas-UTP | ✅ Validada y observada en Nexus · `8083` |
| Cartera Estratégica | ✅ [v2.4.0 · fichas, buscador global y exposición](aplicaciones/cartera-estrategica.md) · Nexus `8085` · OAuth interno + PIN · Indexa API oficial |
| CryptoWallet | ✅ [V1.7.8 y acceso común TRL](aplicaciones/cryptowallet.md) · Nexus `8516` · conciliación Wallet/Pro · Google interno, PIN, privacidad ON · previa independiente `8517` |
| Moon Capital | ✅ [v1.1.0, acceso privado](aplicaciones/moon-capital.md) · Nexus |
| SweepTick | 🧪 [Papel y OKX demo · auditoría y pendientes](aplicaciones/sweeptick.md) · Nexus |
| CiclosBTC | ✅ [v1.1.0, análisis de ciclos BTC/USD](aplicaciones/btc-cycle-lab.md) · Nexus y DigitalOcean |
| RELATICK-CLAUDE | ✅ [Demo congelada](aplicaciones/relatick.md) · Nexus · `1add8a6` |
| Backups Lab | ✅ [Copias y recuperación](aplicaciones/backups-lab.md) · Nexus `8087` |
| Reserva-Pistas histórico en Nexus | ✅ 18 registros reconciliados bajo demanda · sin conflictos |
| Consumos Cupra | ✅ Cloud Run · `9f66a368` · revisión `00009-pon` al 100 % |
| CV | ✅ Firebase Hosting · HTTP `200` · deuda POST-CARTERA |
| Control de Red | ✅ Herramienta local · demo Nexus read-only en `8084` · separación de datos POST-CARTERA |
| Producción DigitalOcean | ✅ App Launch y Reservas; no es runtime de Consumos ni CV |
| Backups Nexus | ⏳ La cobertura global se sigue en [Pendientes](pendientes/backups-drive.md) · [Backups Lab](aplicaciones/backups-lab.md) registra contratos y copias por aplicación |
| Nombres locales | ✅ `replicant` y `nexus` mediante `hosts` en Replicant |

## Cómo usar esta documentación

- **Arquitectura** explica cómo encajan las piezas.
- **Evolución** resume hitos y estado actual; el detalle histórico vive en Change Log.
- **Hosts** describe cada máquina.
- **Red** documenta direccionamiento e inventario.
- **Despliegue** explica los modelos heterogéneos: local, Docker, VPS, Cloud Run y Firebase.
- **Aplicaciones** contiene solo la ficha de infraestructura de cada app.
- **Operación** concentra comandos y procedimientos cortos.
- **Pendientes** conserva el estado y los encargos que deben retomarse sin depender de memoria de chat.
- **Decisiones** registra criterios que no conviene redescubrir cada vez.
- **Descargas** ofrece el documento global y las fichas HTML/PDF derivadas de cada aplicación.

Los estados distinguen entre contenido **implementado en Git**, **probado localmente**, **validado u observado en Nexus** y **validado en producción**. Una evidencia de un entorno no se extrapola a otro.

## Aplicaciones y accesos

El [catálogo de aplicaciones](aplicaciones/index.md) reúne accesos, fichas técnicas y descargas. El [inventario de Cloudflare](red/cloudflare-tunnel.md#inventario-implantado) recoge los hostnames y el tráfico hacia Nexus. CiclosBTC abre su [servicio independiente en Nexus](https://ciclos.thereplicantlab.com/) y conserva el acceso de DigitalOcean. RELATICK-CLAUDE conserva la demo congelada y sus manuales.

[Actualización del inventario · 30/11/2026](cambios/2026-11-30.md).

## Reconciliación documental · 31/10/2026

[Web corporativa y sistema comercial IA](aplicaciones/web-corporativa-trl.md) incorporados al catálogo; Nexus es su centro documental, no su hosting. Cambios del 30/10 registrados con su fuente en las fichas. Los estados anteriores conservan la fecha de su evidencia; no representan una inspección actual de todos los servicios. [Auditoría y publicación pendiente](cambios/2026-10-31.md).
