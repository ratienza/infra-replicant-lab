# Aplicaciones

[Consultar el estado y los pendientes de cada aplicación](../pendientes/index.md).

Catálogo operativo del laboratorio. Cada ficha técnica se abre como documento HTML independiente y autocontenido.

<style>
.app-catalog { display:grid; grid-template-columns:repeat(auto-fit,minmax(270px,1fr)); gap:1rem; margin:1.2rem 0; }
.app-card { --card-accent:#2878a8; display:flex; flex-direction:column; gap:.55rem; padding:1.05rem; border:1px solid color-mix(in srgb,var(--card-accent) 35%,var(--md-default-fg-color--lightest)); border-top:3px solid var(--card-accent); border-radius:.7rem; background:var(--md-code-bg-color); }
.app-card:nth-child(4n+2) { --card-accent:#2d8067; }
.app-card:nth-child(4n+3) { --card-accent:#a66528; }
.app-card:nth-child(4n+4) { --card-accent:#6f6aa8; }
.app-card h2 { margin:0; color:var(--card-accent); font-size:1.2rem; }
.app-card p { margin:0; }
.app-card .app-type { color:var(--card-accent); font-size:.72rem; font-weight:800; letter-spacing:.06em; text-transform:uppercase; }
.app-card dl { display:grid; grid-template-columns:max-content minmax(0,1fr); gap:.22rem .65rem; margin:.25rem 0; font-size:.82rem; }
.app-card dt { font-weight:700; }
.app-card dd { margin:0; min-width:0; overflow-wrap:anywhere; }
.app-card .app-accesses { margin-top:auto; padding-top:.45rem; font-weight:700; }
</style>

<div class="app-catalog" markdown>

<article class="app-card" markdown>
## PULA
<p class="app-type">Búsqueda de alojamiento estudiantil</p>
POC privada para localizar y gestionar apartamentos publicados por SCPU en Pula, Croacia. Incorpora scraping, importación asistida y seguimiento Gmail; no incluye el concepto independiente ErasmusHomes.

<dl><dt>Herramienta</dt><dd>AI Studio + Antigravity</dd><dt>Stack</dt><dd>React, Vite, Express, Gemini</dd><dt>Repositorio</dt><dd><code>ratienza/Pula</code></dd><dt>Deploy</dt><dd>Producción pública existente</dd><dt>Runtime</dt><dd>Google · no modificado</dd><dt>Estado</dt><dd>POC beta Pula / publicada en ambos App Launch</dd><dt>URL</dt><dd><a href="https://pula-erasmus-housing-automator.ai.studio/">Producción</a></dd></dl>

<p class="app-accesses"><a href="../downloads/apps/pula.html">Ficha técnica</a> · <a href="https://pula-erasmus-housing-automator.ai.studio/">Producción</a> · <a href="pula/">Documentación</a></p>
</article>
<article class="app-card" markdown>
## App Launch
<p class="app-type">Portal multientorno</p>
Catálogo de acceso a aplicaciones públicas e internas. Se publica en Nexus y DigitalOcean con catálogos distintos por entorno; las tarjetas navegan hacia servicios, pero no constituyen su runtime.

<dl><dt>Herramienta</dt><dd>Codex</dd><dt>Stack</dt><dd>HTML, CSS, JavaScript</dd><dt>Repositorio</dt><dd><code>ratienza/Apps_Lauch</code></dd><dt>Deploy</dt><dd>Scripts por destino</dd><dt>Runtime</dt><dd>Nginx · Nexus y DigitalOcean</dd><dt>Estado</dt><dd>Operativo</dd><dt>URL</dt><dd><a href="http://192.168.18.220/">Nexus</a></dd></dl>

<p class="app-accesses"><a href="../downloads/apps/app-launch.html">Ficha técnica</a> · <a href="http://192.168.18.220/">Nexus LAN</a> · <a href="https://launch.thereplicantlab.com/">Cloudflare externo</a> · <a href="https://app.raulatienza.com/">DigitalOcean</a></p>
</article>
<article class="app-card" markdown>
## ErasmusHomes · Control del MVP
<p class="app-type">Consola interna de dirección</p>
Panel derivado del roadmap canónico de ErasmusHomes. Resume progreso, prioridades, gates, validación de fin de semana, riesgos, evidencias y sincronización con el SHA de GitHub sin convertirse en fuente paralela.

<dl><dt>Herramienta</dt><dd>Codex</dd><dt>Stack</dt><dd>MkDocs + YAML generado</dd><dt>Repositorio fuente</dt><dd><code>ratienza/ErasmusHomes</code></dd><dt>Repositorio visual</dt><dd><code>ratienza/infra-replicant-lab</code></dd><dt>Deploy</dt><dd>Documentación existente</dd><dt>Runtime</dt><dd>Nexus · <code>8082</code></dd><dt>Estado</dt><dd>Interno / EH-002</dd><dt>URL</dt><dd><a href="erasmushomes-control/">Panel interno</a></dd></dl>

<p class="app-accesses"><a href="../downloads/apps/erasmushomes-control.html">Ficha técnica</a> · <a href="../control/erasmushomes/">Panel de control</a></p>
</article>

<article class="app-card" markdown>
## Salones AV
<p class="app-type">Guía operativa</p>
Guía audiovisual para los salones del Valencia Palace. Incluye Videoconferencia de Sala de Juntas con ayuda interactiva y manual PDF, Pantalla Doble, sonido, conexiones, diagnósticos y mapas.

<dl><dt>Herramienta</dt><dd>Codex</dd><dt>Stack</dt><dd>HTML, Nginx</dd><dt>Repositorio</dt><dd><code>ratienza/salones-av-valencia-palace</code></dd><dt>Deploy</dt><dd>Docker Compose</dd><dt>Runtime</dt><dd>Nexus · <code>8081</code></dd><dt>Estado</dt><dd>Cerrado / operativo</dd><dt>URL</dt><dd><a href="http://192.168.18.220:8081/">Nexus</a></dd></dl>

<p class="app-accesses"><a href="../downloads/apps/salones-av.html">Ficha técnica</a> · <a href="https://app.raulatienza.com/salones/">Producción autenticada</a> · <a href="http://192.168.18.220:8081/">Nexus</a></p>
</article>

<article class="app-card" markdown>
## Reserva-Pistas-UTP
<p class="app-type">Reservas y automatización</p>
Gestiona reservas de pistas de pádel y su programación. Ofrece interfaz web y bot de Telegram para consultar, crear o cancelar operaciones autorizadas.

<dl><dt>Herramienta</dt><dd>Codex</dd><dt>Stack</dt><dd>Python, Flask, Nginx</dd><dt>Repositorio</dt><dd><code>ratienza/Reserva-Pistas-UTP</code></dd><dt>Deploy</dt><dd>Compose + systemd/Nginx</dd><dt>Runtime</dt><dd>Nexus y DigitalOcean</dd><dt>Estado</dt><dd>Operativo</dd><dt>URL</dt><dd><a href="https://app.raulatienza.com/padel/">Producción</a></dd></dl>

<p class="app-accesses"><a href="../downloads/apps/reserva-pistas-utp.html">Ficha técnica</a> · <a href="https://app.raulatienza.com/padel/">Producción</a> · <a href="http://192.168.18.220:8083/">Nexus</a></p>
</article>

<article class="app-card" markdown>
## Consumos Cupra
<p class="app-type">Registro y análisis</p>
Registra y analiza consumos del vehículo, histórico, pendientes y estadísticas. Mantiene la información operativa desde una interfaz web conectada con servicios Google.

<dl><dt>Herramienta</dt><dd>AI Studio + Codex</dd><dt>Stack</dt><dd>React, Vite, Express</dd><dt>Repositorio</dt><dd><code>ratienza/Consumos_Cupra</code></dd><dt>Deploy</dt><dd>Cloud Build</dd><dt>Runtime</dt><dd>Google Cloud Run</dd><dt>Estado</dt><dd>Cerrado / operativo</dd></dl>

<p class="app-accesses"><a href="../downloads/apps/consumos-cupra.html">Ficha técnica</a> · <a href="https://app.raulatienza.com/consumos/">Producción</a></p>
</article>

<article class="app-card" markdown>
## CV de Raúl
<p class="app-type">Perfil profesional</p>
Presenta el currículum y portfolio profesional público. Organiza experiencia, formación y contacto, con una versión descargable en PDF.

<dl><dt>Herramienta</dt><dd>AI Studio</dd><dt>Stack</dt><dd>Vite, Tailwind, PDFKit</dd><dt>Repositorio</dt><dd><code>ratienza/CV-Raul-IA-Estudio-Google-</code></dd><dt>Deploy</dt><dd>Firebase Hosting</dd><dt>Runtime</dt><dd>Firebase</dd><dt>Estado</dt><dd>Operativo / POST-CARTERA</dd><dt>URL</dt><dd><a href="https://cv.raulatienza.com">Producción</a></dd></dl>

<p class="app-accesses"><a href="../downloads/apps/cv-raul.html">Ficha técnica</a> · <a href="https://cv.raulatienza.com">Producción</a></p>
</article>

<article class="app-card" markdown>
## Control de Red
<p class="app-type">Inventario local</p>
Descubre e inventaría dispositivos de la red local. Ayuda a revisar direccionamiento, nombres y estado observable desde Replicant.

<dl><dt>Herramienta</dt><dd>PowerShell + Codex</dd><dt>Stack</dt><dd>PowerShell + demo Python/Docker</dd><dt>Repositorio</dt><dd><code>ratienza/control-red</code></dd><dt>Deploy</dt><dd>Panel local + demo LAN</dd><dt>Runtime</dt><dd>Replicant · Nexus <code>8084</code></dd><dt>Estado</dt><dd>Operativo local / demo read-only</dd></dl>

<p class="app-accesses"><a href="../downloads/apps/control-red.html">Ficha técnica</a> · <a href="http://192.168.18.220:8084/">Demo Nexus read-only</a> · Panel operativo local en Replicant</p>
</article>

<article class="app-card" markdown>
## Cartera Estratégica
<p class="app-type">Análisis financiero</p>
Gestiona y analiza una cartera personal de inversión. La v2.4.0 añade fichas y buscador global con exposición estimada, capital y P&G asignada por producto, cobertura y fechas; conserva los históricos desde el primer registro, y se publica de forma privada mediante Cloudflare Access, Google OIDC interno y PIN de seis cifras. SQLite permanece privada en Nexus y la API oficial de Indexa alimenta exclusivamente su cuenta y sus diez fondos.

<dl><dt>Herramienta</dt><dd>Codex</dd><dt>Stack</dt><dd>Python, Streamlit, SQLite</dd><dt>Repositorio</dt><dd><code>ratienza/cartera-estrategica</code></dd><dt>Deploy</dt><dd>Docker Compose</dd><dt>Runtime</dt><dd>Nexus · <code>8085</code></dd><dt>Estado</dt><dd>v2.4.0 · buscador y exposición por empresas</dd><dt>URL pública</dt><dd><a href="https://cartera.thereplicantlab.com/">Cartera protegida</a></dd></dl>

<p class="app-accesses"><a href="../downloads/apps/cartera-estrategica.html">Ficha técnica</a> · <a href="https://cartera.thereplicantlab.com/">Acceso protegido</a> · <a href="http://192.168.18.220:8085/">Nexus LAN</a> · <a href="http://192.168.18.220/">App Launch</a></p>
</article>

<article class="app-card" markdown>
## CryptoWallet
<p class="app-type">Cartera cripto privada · V1.7.8 desplegada</p>
Seguimiento y liquidez con FIFO. El botón único de Bit2Me detecta abonos bancarios EUR, concilia el traspaso Wallet→Pro sin duplicados y muestra compras USDC/EUR y BTC/USDC con sus comisiones reales. La valoración en USD conserva la fuente histórica del par; toda operación requiere revisión/confirmación. Privacidad, Google, PIN y backups activos.

<dl><dt>Herramienta</dt><dd>Codex</dd>
<dt>Stack</dt><dd>Python · Streamlit · SQLite</dd>
<dt>Repositorio</dt><dd><code>ratienza/cryptowallet</code> · privado</dd>
<dt>Deploy</dt><dd>Docker Compose</dd>
<dt>Runtime</dt><dd>Nexus · producción privada</dd>
<dt>Estado</dt><dd>V1.7.8 productiva · previa independiente</dd>
<dt>URL pública</dt><dd>Cloudflare Access</dd>
</dl>
<p class="app-accesses"><a href="../downloads/apps/cryptowallet.html">Ficha técnica</a> · <a href="https://cryptowallet.thereplicantlab.com/" target="_blank" rel="noopener">Entrar</a> · <a href="cryptowallet/">Documentación</a></p>
</article>

<article class="app-card" markdown>
## Replicant Lab
<p class="app-type">Documentación operativa</p>
Documenta infraestructura, despliegue y operación del laboratorio. Genera un sitio navegable y versiones portables HTML/PDF desde fuentes Markdown canónicas.

<dl><dt>Herramienta</dt><dd>Codex</dd><dt>Stack</dt><dd>MkDocs, Mermaid, Nginx</dd><dt>Repositorio</dt><dd><code>ratienza/infra-replicant-lab</code></dd><dt>Deploy</dt><dd>Docker Compose</dd><dt>Runtime</dt><dd>Nexus · <code>8082</code></dd><dt>Estado</dt><dd>Operativo</dd><dt>URL</dt><dd><a href="http://192.168.18.220:8082/">Nexus</a></dd></dl>

<p class="app-accesses"><a href="../downloads/apps/replicant-lab.html">Ficha técnica</a> · <a href="http://192.168.18.220:8082/">Nexus</a></p>
</article>


<article class="app-card" markdown>
## Backups Lab
<p class="app-type">Copias y recuperación aislada</p>
Copias y recuperación aislada con contratos versionados. Descubrimiento y alta auditada, con nuevos horarios desactivados por defecto. La ficha distingue detección, alta y cobertura de copia efectiva.
<dl><dt>Herramienta</dt><dd>Codex</dd><dt>Stack</dt><dd>React,FastAPI,SQLite,rclone</dd><dt>Repositorio</dt><dd><code>ratienza/backups-lab</code></dd><dt>Runtime</dt><dd>Nexus ·8087</dd><dt>Estado</dt><dd>Operativo · Nexus</dd><dt>Acceso</dt><dd>Cloudflare Access y operaciones privadas</dd></dl>
<p class="app-accesses"><a href="../downloads/apps/backups-lab.html">Ficha técnica</a> · <a href="https://backups.thereplicantlab.com/">HTTPS</a> · <a href="http://192.168.18.220:8087/">LAN</a> · <a href="backups-lab/">Manual</a></p>
</article>

<article class="app-card" markdown>
## Web corporativa TRL
<p class="app-type">Web y atención comercial con IA</p>
Sitio público en DigitalOcean/Nginx y sistema comercial con Cloudflare Worker, colas, backend Python, OpenAI y Gmail. Nexus conserva su ficha técnica; documentación comercial, identidad y campañas permanecen privadas.

<p class="app-accesses"><a href="../downloads/apps/web-corporativa-trl.html">Ficha técnica</a> · <a href="https://thereplicantlab.com/">Web pública</a> · <a href="web-corporativa-trl/">Documentación y fuentes privadas</a></p>
</article>
<article class="app-card" markdown>
## RELATICK-CLAUDE
<p class="app-type">Plataforma de soporte · Demo congelada</p>
Portal de incidencias, kanban, supervisión, estadísticas e informes con configuración por organización, sede y departamento. Demo Nexus: `demo-v1.0-beta` (`1add8a6`).

<dl><dt>Herramienta</dt><dd>Claude Code</dd><dt>Stack</dt><dd>TypeScript, Next.js, React, Prisma, PostgreSQL</dd><dt>Deploy</dt><dd>Docker Compose</dd><dt>Runtime</dt><dd>Nexus · Cloudflare Access</dd><dt>Correo de pruebas</dt><dd>Mailpit persistente</dd></dl>

<p class="app-accesses"><a href="../downloads/apps/relatick.html">Ficha técnica</a> · <a href="../downloads/apps/relatick.pdf">Ficha PDF</a> · <a href="relatick/">Documentación</a> · <a href="relatick-operacion/">Manuales y operación</a> · <a href="https://relatick.thereplicantlab.com/">Entrar</a></p>
</article>
<article class="app-card" markdown>
## Moon Capital
<p class="app-type">Preventas y nodos · Acceso privado</p>
Seguimiento y conciliación de inversiones en preventas y nodos. FastAPI, SQLite y React. La ficha documenta fuentes, renovación de precios y verificación de las copias. Nexus sirve v1.1.0 con Cloudflare Access y credencial de aplicación.

<p class="app-accesses"><a href="../downloads/apps/moon-capital.html">Ficha técnica</a> · <a href="moon-capital/">Documentación</a> · <a href="https://mooncapital.thereplicantlab.com/">Entrar</a></p>
</article>

<article class="app-card" markdown>
## CiclosBTC
<p class="app-type">Análisis de Bitcoin · Nexus y DigitalOcean</p>
Reloj, escenarios, hitos, patrones y estacionalidad de BTC/USD. El panel distingue los cierres diarios del precio intradía y permite comparar hipótesis. La versión 1.1.0 dispone de un servicio independiente en Nexus y de una entrada en DigitalOcean.

<p class="app-accesses"><a href="../downloads/apps/btc-cycle-lab.html">Ficha técnica</a> · <a href="btc-cycle-lab/">Documentación</a> · <a href="https://ciclos.thereplicantlab.com/">Nexus</a> · <a href="https://app.raulatienza.com/btc-cycle-lab/">DigitalOcean</a></p>
</article>
<article class="app-card" markdown>
## SweepTick
<p class="app-type">Trading simulado BTC/USDC · Nexus</p>
Papel con datos públicos y demo de OKX con saldo virtual. Panel de posiciones, diario y riesgo. OKX demo está en fase de validación supervisada.

<dl><dt>Herramienta</dt><dd>Claude Code</dd><dt>Stack</dt><dd>Python, CCXT, SQLite</dd><dt>Runtime</dt><dd>Nexus · Cloudflare Access y PIN</dd></dl>

<p class="app-accesses"><a href="../downloads/apps/sweeptick.html">Ficha técnica</a> · <a href="../downloads/apps/sweeptick.pdf">Ficha PDF</a> · <a href="sweeptick/">Documentación y auditoría</a> · <a href="https://sweeptick.thereplicantlab.com/">Entrar</a></p>
</article>
</div>

`Checkout ≠ Runtime` y `Tarjeta App Launch ≠ Runtime local`.
