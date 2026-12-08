# Aplicación · App Launch

## Alta del 6 de diciembre de 2026

Nexus sirve 15 tarjetas. [SweepTick](sweeptick.md) enlaza al panel por HTTPS y a la auditoría privada. La tarjeta utiliza el PNG de 32 px que declara el panel como favicon. El alta queda aplicada al catálogo servido de Nexus. La próxima publicación desde Git debe incorporar el alta para conservarla.

## Pendientes al 1 de diciembre de 2026

- **Catálogo Nexus.** Añadir los enlaces secundarios a las fichas de Backups Lab y CryptoWallet. La tarjeta de CiclosBTC ya apunta al microservicio, con redirección desde el enlace antiguo.
- **Git y destinos.** Conciliar [#32](https://github.com/ratienza/Apps_Lauch/pull/32) y [#33](https://github.com/ratienza/Apps_Lauch/pull/33) con [#37 fusionado](https://github.com/ratienza/Apps_Lauch/pull/37), y comprobar el [#29 de navegación](https://github.com/ratienza/Apps_Lauch/pull/29) contra el catálogo publicado. Validar enlaces y móvil por separado en Nexus y DigitalOcean. [Mejoras opcionales](../pendientes/app-launch.md).

Catálogo **multientorno** y capa de navegación para acceder a aplicaciones públicas y servicios internos. Se publica en Nexus y DigitalOcean; la presentación es común, pero cada entorno puede recibir un catálogo diferente. App Launch no es el runtime de las aplicaciones enlazadas.

## Accesos

- **Ficha técnica:** [HTML autocontenido](/downloads/apps/app-launch.html)
- **Aplicación / Nexus:** [App Launch interno](http://192.168.18.220/)
- **Aplicación / producción:** [App Launch público](https://app.raulatienza.com/)
- **Cartera Estratégica / Nexus:** [Aplicación LAN](http://192.168.18.220:8085/)

## Estado histórico auditado · 29/08/2026

| Campo | DigitalOcean | Nexus |
|---|---|---|
| Desarrollo | Codex · HTML/CSS/JavaScript | Mismo origen |
| Repositorio | `ratienza/Apps_Lauch` · `main` · `bf6ba47` | Mismo origen |
| URL | `http://app.raulatienza.com` y `https://app.raulatienza.com` | `http://192.168.18.220` |
| Publicación | Nginx del host · `/opt/portal` | Compose `app-launch` · Nginx `1.27-alpine` |
| Puerto | `80/443`, sin puerto explícito | `80 → 80/tcp` |
| Catálogo activo | `catalogs/public.json → apps.json` | `catalogs/nexus.json → apps.json` |
| Validación | HTTP/HTTPS, HTML, PNG y JSON: `200` | HTML, PNG y JSON: `200`; servicios enlazados sanos |

Aquella validación se realizó el **29/08/2026**. GitHub y el checkout local coincidieron entonces en el SHA indicado; ambos catálogos desplegados respondieron `200`. El SHA de la tabla no representa el estado Nexus actual.

## Catálogos · contraste del 30/11/2026

Nexus servía 14 tarjetas en ese corte. Replicant Lab y el panel ErasmusHomes abren la documentación interna. Cartera Estratégica, CryptoWallet, Backups Lab, Moon Capital y RELATICK-CLAUDE abren sus accesos protegidos. La tarjeta de Nexus abre [CiclosBTC](https://ciclos.thereplicantlab.com/). La ruta histórica `/btc-cycle-lab/` redirige al dominio dedicado. Control de Red, Pádel, Salones, Consumos Cupra, CV y PulaHomes completan el catálogo Nexus.

El [catálogo versionado para DigitalOcean](https://github.com/ratienza/Apps_Lauch/blob/main/catalogs/public.json) incluye Pádel, Consumos, Salones, CV, PulaHomes y CiclosBTC. Se comprobaron las dos rutas de CiclosBTC y la tarjeta RELATICK en el catálogo servido de Nexus. [Índice técnico y fichas](index.md).

## Catálogo Nexus histórico · 04/10/2026

El [PR #19](https://github.com/ratienza/Apps_Lauch/pull/19) de `ratienza/Apps_Lauch` se integró con CI verde en `main@27a1a179158f874dea52a2748f1bcd20c2091c6a`. El checkout Nexus coincide con ese SHA; el catálogo servido y su script de verificación respondieron HTTP `200`. La tarjeta **Cartera Estratégica v2.0.0** abre su hostname protegido; el enlace secundario **Documentación** abre directamente la ficha vigente. Se comprobó el clic en navegador y la URL de destino. La ruta LAN de Cartera `:8085` sigue disponible por separado. Esta comprobación no revalida el despliegue público de DigitalOcean ni una sesión autenticada de Cloudflare Access.

## Arquitectura y funcionamiento

`index.html` carga `./apps.json` en tiempo de ejecución y crea las tarjetas mediante nodos DOM. Nombre, descripción y acción se asignan con `textContent`; el manifiesto no se interpreta como HTML.

El despliegue publica solo `index.html`, el fondo y el catálogo seleccionado renombrado como `apps.json`. DigitalOcean no recibió `catalogs/nexus.json`, direcciones `192.168.18.220`, puertos `8081–8083` ni nombres exclusivos del laboratorio.

En Nexus el contenedor monta en solo lectura:

```text
/home/raul/app-launch/site       → /usr/share/nginx/html
/home/raul/app-launch/nginx.conf → /etc/nginx/conf.d/default.conf
```

Usa una red Compose propia, no tiene persistencia funcional y se recupera con `restart: unless-stopped`.

## Catálogos y cápsulas · comprobación histórica

El catálogo público contiene Reservas, Consumos Cupra, Multimedia VPalace, CV y PULA. El catálogo Nexus incorpora además la tarjeta **Cartera Estratégica v2.0.0**, que abre el acceso público protegido y enlaza directamente su [ficha vigente](https://docs.thereplicantlab.com/aplicaciones/cartera-estrategica/); la URL LAN de la misma aplicación sigue siendo `http://192.168.18.220:8085/`. También incluye Replicant Lab, ErasmusHomes · Control del MVP, Control de Red, Reservas, Multimedia VPalace y enlaces externos a Consumos, CV y PULA. En ambos catálogos PULA apunta a `https://pula-erasmus-housing-automator.ai.studio/`.

Las tarjetas usan la acción uniforme **Entrar** y cápsulas breves: `NEXUS`, `DIGITAL` o `REPLICANT` indican ubicación; el resto describe tecnologías relevantes, como `DOCKER`, `NGINX`, `PYTHON`, `FIREBASE APP HOSTING`, `CLOUD RUN` o `POWERSHELL`. CV se presenta correctamente como **Firebase App Hosting** sobre Cloud Run. Las cápsulas son informativas, no healthchecks.

**ErasmusHomes · Control del MVP** abre su panel derivado dentro del runtime documental de Replicant Lab. **Control de Red** aparece únicamente en Nexus: `Entrar` abre su demo Docker read-only mediante `red.thereplicantlab.com` y el acceso secundario abre la ficha técnica protegida en `docs.thereplicantlab.com`. El panel operativo y su inventario siguen siendo locales de Replicant/Windows. Un enlace presente en un catálogo no implica que su aplicación se ejecute en el host del launcher.

**Cartera Estratégica** aparece únicamente en el catálogo Nexus. Su tarjeta enlaza el hostname protegido por Cloudflare Access; la ruta LAN `:8085` permanece accesible por separado. La ficha y sus portables se publican mediante Replicant Lab, no dentro del contenedor de Cartera.

!!! important "Regla"
    `Tarjeta App Launch ≠ Runtime local`.

## Actualización y rollback

```powershell
powershell -ExecutionPolicy Bypass -File .\deploy\deploy.ps1 -Target public
powershell -ExecutionPolicy Bypass -File .\deploy\verify.ps1 -Target public
powershell -ExecutionPolicy Bypass -File .\deploy\deploy.ps1 -Target nexus
powershell -ExecutionPolicy Bypass -File .\deploy\verify.ps1 -Target nexus
```

La actualización permanente debe partir de `main`. Para rollback se revierte el cambio en Git mediante una rama/PR y se vuelve a desplegar el destino afectado; no se copian ficheros desde un host hacia GitHub.

## Flujo de cambio

```text
catálogos versionados → validación local → rama/PR/checks → main → despliegue del destino → verify.ps1
```

`catalogs/inventory.json` protege el inventario esperado y `scripts/validate_catalogs.py` evita deriva entre los catálogos, enlaces, acciones y cápsulas. Todo cambio debe validar el destino público y/o Nexus que alcance; el flujo general de gobierno permanece en [Work–Codex–Git](/gobierno/flujo-work-codex-git/).

## Seguridad y límites

- El repositorio no contiene claves ni configuración local real; `deploy/local.settings.psd1` está ignorado.
- La portada pública no solicita contraseña. La autenticación pertenece a cada aplicación enlazada.
- Nexus es HTTP de LAN; no se declara HTTPS interno.
- App Launch usa el puerto `80` de Nexus. CiclosBTC usa `8080/tcp` dentro de su propia red Docker y el gateway escucha en loopback `8092`.
- El despliegue público conserva algunos assets PWA históricos no versionados en `/opt/portal/assets`; no intervienen en la portada actual y quedan como deriva a limpiar solo mediante un cambio Git deliberado.

## Pruebas realizadas

- Verificación versionada `public`: catálogo exacto, ausencia de referencias Nexus y HTTP/HTTPS correctos.
- Verificación versionada `nexus`: catálogo exacto y salud HTTP de `8081`, `8082` y `8083`.
- `nginx -t` correcto en DigitalOcean.
- Comprobación visual automatizada de escritorio y móvil incluida en el cierre documental.

## Acceso externo mediante Cloudflare

Además del acceso LAN, App Launch de Nexus está publicado en `https://launch.thereplicantlab.com/` mediante el Tunnel `replicant-launch` hacia `http://localhost:80`. La conexión se inicia desde Nexus y no abre puertos en el router. La ruta respondió HTTP `200` el 06/09/2026.

El acceso externo exige Google mediante Cloudflare Access. App Launch no guarda usuarios ni autoriza aplicaciones: cada hostname publicado tiene su propia aplicación y política Access. Salones, documentación, Pádel y Control de Red se publican con el mismo Tunnel; el PR `Apps_Lauch#15` ya fusionado incorporó sus URLs protegidas, observadas también en el catálogo servido el 08/10/2026. El Launch de DigitalOcean sigue existente y no se retira en esta fase.

## CryptoWallet y catálogo observado · 08/10/2026

El catálogo Nexus servido contiene diez tarjetas y ya abre `https://cryptowallet.thereplicantlab.com/`. CryptoWallet V1.0 es producción privada independiente de su previa; [ficha vigente](cryptowallet.md). La descripción del catálogo aún habla de borradores y falta el enlace secundario a la ficha: ajuste de metadatos pendiente en App Launch. Este cierre no modifica catálogo ni despliega Launch; no afirma que sus archivos locales coincidan por completo con Git. Checkout Nexus en `27a1a179158f874dea52a2748f1bcd20c2091c6a`, con archivos operativos locales no versionados conservados.

## Revisión de vigencia · 31/10/2026

Identidad TRL incorporada a main el 30/10 (`fa1a225`, cambio `781882d`). Se conservan colores propios de pastillas y favicon. La solicitud de abrir todas las apps en ventana nueva no está acreditada por ese HEAD; no marcarla resuelta. Fuente: [README y código](https://github.com/ratienza/Apps_Lauch).
