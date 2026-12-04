# Aplicación · Salones AV

## Versión publicada el 4 de diciembre de 2026

La revisión [`a920e0e`](https://github.com/ratienza/salones-av-valencia-palace/commit/a920e0e45ffd9b709720dcb81f5c32c0c66ac599) añade **Videoconferencia** después de Sonido. La guía de Sala de Juntas cubre preparación, equipo, cámara y botonera, portátiles, preguntas frecuentes y diagnóstico de incidencias. Incluye la descarga del manual PDF de seis páginas. Esta promoción incorpora también Pantalla Doble y las actualizaciones intermedias de diagnósticos, mapas y navegación.

| Entorno | Videoconferencia | Manual de Sala de Juntas |
|---|---|---|
| Nexus · Cloudflare Access | [Abrir guía](https://salones.thereplicantlab.com/videoconferencia.html) | [PDF](https://salones.thereplicantlab.com/output/pdf/Manual_Videoconferencia_Sala_de_Juntas_SH_Valencia_Palace.pdf) |
| DigitalOcean · autenticación HTTP | [Abrir guía](https://app.raulatienza.com/salones/videoconferencia.html) | [PDF](https://app.raulatienza.com/salones/output/pdf/Manual_Videoconferencia_Sala_de_Juntas_SH_Valencia_Palace.pdf) |

- **Nexus:** avance rápido de `main` sobre el montaje de solo lectura y comprobación HTTP de los 59 archivos contra Git. En escritorio y móvil se probaron navegación, imágenes, preguntas, diagnóstico y descarga. El acceso HTTPS anónimo recibió la redirección de Cloudflare Access.
- **DigitalOcean:** bundle verificado, release estática de 59 archivos y activación mediante `/opt/salones`. Se cotejó el contenido con Git, se probaron portada, Videoconferencia, Pantalla Doble y PDF en Nginx local y se confirmó HTTP 401 anónimo en sus rutas HTTPS.
- **PDF:** 3.570.333 bytes y SHA-256 `1398ec116ceb9243043662016f87055267ee8b251e1c4bae1f764a8b3da6a349` en los dos orígenes.
- **Reversión:** revisión previa `21cf9270aadeede9a9171e4cfb7ce32217b87317` en Git. La release anterior permanece en `/opt/salones-releases/` y puede activarse con `scripts/deploy-static.py --rollback 21cf9270aadeede9a9171e4cfb7ce32217b87317`.

## Pendientes al 1 de diciembre de 2026 · registro histórico

Sin entregable abierto identificado en la ficha ni en las incidencias consultadas. Pantalla Doble, diagnósticos, mapas, menús y la guía de atril están documentados en la entrega.

Documentación operativa audiovisual interna para el personal del SH Valencia Palace: panel, pantallas LED, traslado, conexión de cliente, sonido, música ambiental, streaming, mapas PL1/PL6, sincronización de micrófonos y diagnóstico guiado.

## Accesos

- **Ficha técnica:** [HTML autocontenido](/downloads/apps/salones-av.html)
- **Aplicación / Nexus:** [Salones AV](http://192.168.18.220:8081/)
- **Aplicación / producción:** [Salones AV](https://app.raulatienza.com/salones/) — requiere autenticación.

## Ficha de infraestructura

| Campo | Nexus | DigitalOcean |
|---|---|---|
| Repo | ratienza/salones-av-valencia-palace | Mismo repositorio privado |
| Rama / SHA | main · a920e0e45ffd9b709720dcb81f5c32c0c66ac599 | Mismo SHA |
| Runtime | Contenedor salones-av, imagen nginx:alpine | Nginx del host |
| Publicación | 192.168.18.220:8081 → 80/tcp | /salones/ sobre HTTPS y autenticación |
| Contenido | proyecto_html por bind mount de solo lectura | Release estática extraída únicamente de proyecto_html |
| Inicio | restart: unless-stopped | Nginx habilitado al arranque |
| Persistencia | Sin base de datos; preferencia de tema en el navegador | Igual |

## Funcionalidad consolidada

La revisión de septiembre añadió panel renovado, modo claro/oscuro, música ambiental, streaming, guía de sincronización de micros, diagnóstico interactivo con búsqueda y filtros, y acceso al asistente AV externo. También actualizó sonido, conexiones, mapas, recursos gráficos y checklists imprimibles.

El PR salones-av-valencia-palace#4 incorporó la corrección y la validación automatizada. El PR #5 ajustó la documentación del mecanismo de despliegue.

## Despliegue y rollback

Nexus sirve el checkout mediante bind mount. Un avance rápido de main actualiza el contenido sin reconstruir la imagen cuando Compose, la imagen y las dependencias no cambian.

DigitalOcean recibe un bundle Git completo y verificado del main canónico. Un script extrae solo proyecto_html, crea una release con manifiesto SHA-256 y activa la release. Se conservan la copia anterior y las releases previas para rollback. Credenciales, certificados y configuración Nginx permanecen fuera de Git.

## Compose y bind mounts

La deriva histórica permanece resuelta. Compose publica únicamente en la IP LAN de Nexus y monta ./proyecto_html:/usr/share/nginx/html:ro. El mount no oculta código incluido en una imagen propia: nginx:alpine aporta el servidor y Git aporta deliberadamente todo el contenido estático.

## Validación del 05/09/2026 · registro histórico

- GitHub, Replicant, Nexus y el checkout de DigitalOcean quedaron en b88de54a1fe1c42d359fd7dd83b2048ca7d86bb2.
- Los 42 blobs publicables de Git, Nexus y DigitalOcean compartieron el mismo hash agregado.
- El check de GitHub pasó en los PR #4 y #5.
- La suite Playwright pasó 84 comprobaciones sobre las 13 páginas en local y en Nexus: rutas, assets, anclas, escritorio, móvil, tema, checklists, impresión y todas las ramas del diagnóstico.
- Las siete salidas de impresión comprobadas usaron tamaño A4.
- Nexus respondió 200 en 8081; el contenedor permaneció activo, sin recreación, y Compose validó correctamente.
- DigitalOcean redirigió HTTP a HTTPS y respondió 401 sin credenciales en portada, Streaming y assets. El portal principal siguió respondiendo 200.
- Nginx validó su configuración; el certificado observado para app.raulatienza.com era válido hasta el 28/11/2026.
- No se validaron físicamente cámaras, micrófonos, pantallas, tablets, patching ni procedimientos sobre hardware.

## Seguridad y límites

La aplicación contiene inventario y direcciones internas necesarias para la operación. El repositorio es privado, Nexus limita el bind a la LAN y DigitalOcean exige autenticación. No se versionan credenciales ni configuración privada del proxy.

## Alcance de esta ficha

La documentación funcional y los procedimientos detallados permanecen en el repositorio de la aplicación.

## Acceso externo y seguridad

El acceso LAN actual permanece en [http://192.168.18.220:8081](http://192.168.18.220:8081). El hostname externo [https://salones.thereplicantlab.com](https://salones.thereplicantlab.com) está implantado mediante el Tunnel `replicant-launch` hacia ese origen Nexus y protegido por Cloudflare Access + Google con una política independiente. DigitalOcean tiene su acceso independiente en `/salones/` con autenticación HTTP.
