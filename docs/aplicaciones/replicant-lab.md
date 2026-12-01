# Aplicación · Replicant Lab

## Pendientes al 1 de diciembre de 2026

- **Docs TRL.** Este [registro del 1 de diciembre](../pendientes/index.md) y las fichas reúnen el inventario de pendientes. Queda conciliar el [PR #86 de CryptoWallet](https://github.com/ratienza/infra-replicant-lab/pull/86) y los [PR #82](https://github.com/ratienza/infra-replicant-lab/pull/82) y [#83](https://github.com/ratienza/infra-replicant-lab/pull/83) de CiclosBTC con las publicaciones posteriores.
- **Business Hub.** Acceso Google operativo mediante Cloudflare Access. Queda enlazar este registro desde el inventario comercial y resolver la selección de originales de marca en el [PR #16](https://github.com/ratienza/replicant-lab-business/pull/16).
- **Nexus.** Pendientes el ensayo de recuperación integral, la comprobación de accesos y la revisión de alertas. [Detalle de infraestructura](../pendientes/nexus.md).

Documentación canónica del laboratorio: arquitectura, hosts, red, despliegues, operación, decisiones, pendientes y fichas técnicas de aplicaciones.

## Accesos

- **Ficha técnica:** [HTML autocontenido](/downloads/apps/replicant-lab.html)
- **Aplicación / Nexus:** [Replicant Lab](http://192.168.18.220:8082/)

## Estado auditado

| Campo | Valor |
|---|---|
| Desarrollo | Codex / MkDocs / Mermaid |
| Repositorio | `ratienza/infra-replicant-lab` · `main` |
| Punto de partida del cierre | `0134f5bdf932128de47545a03acab593027f797f` |
| Nexus | `/opt/apps/infra-replicant-lab` · checkout limpio observado |
| Servicio | Compose `docs` · contenedor `infra-replicant-docs` |
| Imagen | `infra-replicant-docs:local`, construida desde el `Dockerfile` |
| URL / puerto | `http://192.168.18.220:8082` · `192.168.18.220:8082 → 80/tcp` |
| Reinicio | `restart: unless-stopped` |

## Arquitectura y funcionamiento

Markdown, `mkdocs.yml` y los recursos de `docs/` son la fuente de verdad. El pipeline calcula una huella SHA-256, construye MkDocs en modo estricto y genera el dossier global y las fichas HTML/PDF individuales.

El Dockerfile usa dos etapas: Python/MkDocs construye el sitio y Nginx `1.27.4-alpine` sirve únicamente el resultado estático. El runtime no usa `mkdocs serve`, bind mounts, base de datos ni almacenamiento persistente.

## Actualización y rollback

```bash
cd /opt/apps/infra-replicant-lab
git switch main
git pull --ff-only origin main
docker compose up -d --build
```

La actualización se realiza solo después de integrar el PR. Para rollback se revierte el cambio mediante GitHub, se actualiza de nuevo `main` y se reconstruye exclusivamente este servicio; no se recupera código desde el contenedor.

## Pruebas realizadas

- `python scripts/docs_pipeline.py generate --screenshots`: correcto.
- `python scripts/docs_pipeline.py check`: sincronía correcta.
- El pipeline valida navegación MkDocs, Mermaid, HTML/PDF y las fichas individuales a partir de los recuentos versionados.
- El dossier global y todas las fichas HTML/PDF incluidas en el pipeline quedan sincronizados.
- Runtime Nexus observado con respuesta `200` el 13/08/2026; la nueva versión se valida de nuevo tras el merge.

## Seguridad, dependencias y pendientes

- No almacena secretos, datos vivos ni backups; GitHub contiene solo documentación y configuración versionable.
- La tipografía remota del tema es opcional: una caída de Google Fonts no bloquea el contenido ni los recursos locales.
- Depende de GitHub para actualización y de Docker para reconstrucción; no depende de las aplicaciones documentadas para servir el sitio.
- Pendiente transversal: definir y probar la política de backup/restauración de Nexus. La documentación está en Git, pero eso no sustituye los backups de datos de otras aplicaciones.

## Acceso externo y seguridad

Replicant Lab sigue accesible en LAN mediante [http://192.168.18.220:8082](http://192.168.18.220:8082). El hostname externo [https://docs.thereplicantlab.com](https://docs.thereplicantlab.com) está implantado mediante el Tunnel `replicant-launch` hacia ese origen Nexus y protegido por Cloudflare Access + Google con una política independiente.

## Documentación CryptoWallet · 08/10/2026

Se incorporan la ficha CryptoWallet V1.0, infraestructura/Cloudflare y límites V2. El pipeline registra once fichas de aplicación además del dossier global, doce parejas HTML/PDF. La huella de fuentes identifica el contenido servido y se comprueba después de publicar; no se recrea ningún contenedor financiero.

Primera publicación del cierre CryptoWallet comprobada el 08/10/2026 en `main@c0757ed`: 58 rutas de navegación HTTP 200 y 25 descargas idénticas a Git. Solo se recreó documentación; contenedores financieros y huellas de SQLite productivas intactos. El registro [RL-CW-DOC-001](../encargos/RL-CW-DOC-001.md) conserva integración/CI/evidencia y la huella identifica los derivados finales.

## Actualización Backups Lab v1.1.3 ·15/10/2026

La ficha canónica de [Backups Lab](backups-lab.md) registra contratos versionados de captura/recuperación, estados de compatibilidad y las nuevas pruebas Drive/recuperación de CryptoWallet y Control Red. Son doce fichas individuales más el dossier global: trece parejas HTML/PDF regeneradas por el mismo pipeline. [Descargas](https://docs.thereplicantlab.com/descargas/) y [cambios](../cambios/2026-10-15.md). La cobertura sigue limitada a nueve contratos declarados; no equivale al respaldo integral del host.

## Histórico · Backups Lab v1.1.2 ·12/10/2026

Se actualiza la ficha canónica de [Backups Lab](backups-lab.md) al cierre aprobado v1.1.2: fichas compactas, candidatas independientes separadas y siete orígenes vinculados plegados/fuera de contadores y copias. Son doce fichas individuales más el dossier global: trece parejas HTML/PDF regeneradas por el mismo pipeline. [Descargas](https://docs.thereplicantlab.com/descargas/) y [cambios](../cambios/2026-10-12.md). La protección de Drive abarca nueve contratos declarados; el respaldo integral del host sigue separado.

## Revisión documental · 31/10/2026

El catálogo pasa a trece fichas con [web corporativa TRL](web-corporativa-trl.md), distinta de este sitio MkDocs y del Business Hub privado. Arquitectura y operaciones completas, identidad y campañas permanecen en su repositorio privado; el índice técnico enlaza las fuentes. [Estado de integración y publicación](../cambios/2026-10-31.md): no se considera publicado por regenerar los derivados.
