# Cloudflare · publicación externa segura

Guía canónica de publicación externa de Replicant Lab. Documenta el estado implantado de **Cloudflare Tunnel + Cloudflare Access + Google IdP** para servicios seleccionados de Nexus.

!!! success "Estado vigente"
    **Inventario documentado:** el Tunnel `replicant-launch` enlaza los seis servicios iniciales, CryptoWallet, Backups Lab, Moon Capital, RELATICK-CLAUDE, Mailpit, Soporte SH y el Business Hub. CiclosBTC publica su propio origen en Nexus y usa la lista de cuentas autorizadas de Launch. Google y las políticas independientes de los seis hostnames iniciales constan en RL-CF-002.

    **Pendiente operativo:** revisar las políticas activas de las rutas restantes, probar el acceso autorizado desde móvil y mantener monitorización y recuperación.

    **No implantado:** Authentik. Se conserva únicamente como posible evolución futura.

## Objetivo

Publicar servicios de Nexus desde Internet sin abrir puertos entrantes en el router doméstico y sin exponer directamente la IP pública de la vivienda.

`cloudflared` se ejecuta en Nexus y mantiene una conexión **saliente** con Cloudflare. Cloudflare proporciona DNS, HTTPS, autenticación mediante Google y autorización mediante Access antes de entregar tráfico al Tunnel.

## Arquitectura

```mermaid
flowchart TB
    U["Usuario externo"] --> C["Cloudflare DNS y HTTPS"]
    C --> A["Access: política del hostname"]
    A <--> G["Google IdP"]
    A --> T["Tunnel replicant-launch"]
    T --> F["cloudflared en Nexus"]
    F --> L["Launch, Docs y Hub"]
    F --> B["CiclosBTC · servicio propio"]
    F --> S["Salones, Pádel, Red y Backups"]
    F --> E["Cartera, CryptoWallet y Moon Capital"]
    F --> W["RELATICK-CLAUDE, Mailpit y Soporte SH"]
```

### Regla esencial

**Tunnel ≠ autenticación.** El Tunnel transporta tráfico. **Google** autentica la identidad y **Cloudflare Access** decide si esa identidad puede entrar en cada aplicación.

Los servicios protegidos tienen su política Access. El dominio de CiclosBTC requiere autenticación Google y validación de su audiencia en el conector. Launch redirige el enlace histórico al dominio de CiclosBTC. La copia de DigitalOcean tiene su propio acceso.

## Inventario implantado

| Servicio | Hostname o ruta | Origen en Nexus |
|---|---|---|
| Replicant Launch | `launch.thereplicantlab.com` | `http://localhost:80` |
| Replicant Salones | `salones.thereplicantlab.com` | `http://192.168.18.220:8081` |
| Replicant Docs | `docs.thereplicantlab.com` | `http://192.168.18.220:8082` |
| Replicant Padel | `padel.thereplicantlab.com` | `http://192.168.18.220:8083` |
| Replicant Red | `red.thereplicantlab.com` | `http://192.168.18.220:8084` |
| Cartera Estratégica | `cartera.thereplicantlab.com` | `http://192.168.18.220:8085` |
| CryptoWallet producción · acceso protegido observado | `cryptowallet.thereplicantlab.com` | `http://127.0.0.1:8516` |
| CryptoWallet previa · acceso protegido observado | `cryptowallet-preview.thereplicantlab.com` | `http://127.0.0.1:8517` |
| Backups Lab | `backups.thereplicantlab.com` | `http://192.168.18.220:8087` |
| Moon Capital | `mooncapital.thereplicantlab.com` | `http://127.0.0.1:8766` · proxy Nginx |
| RELATICK-CLAUDE · demo | `relatick.thereplicantlab.com` | `http://192.168.18.220:8088` |
| Mailpit · correo de pruebas | `mailpit.thereplicantlab.com` | `http://192.168.18.220:8089` |
| Soporte SH · réplica Relatick | `soportesh.thereplicantlab.com` | `http://127.0.0.1:8190` |
| Business Hub privado | `hub.thereplicantlab.com` | `http://127.0.0.1:8091` |
| CiclosBTC | `ciclos.thereplicantlab.com` | `http://127.0.0.1:8092` |

**Alta observada el 6 de diciembre.** [SweepTick](../aplicaciones/sweeptick.md) sirve el panel en `8540/tcp` y publica `sweeptick.thereplicantlab.com`. El acceso exterior anónimo redirige a Cloudflare Access. El origen también responde directamente por HTTP en la LAN. La configuración exacta de ingress y audiencia queda por comprobar.

Los orígenes de la tabla corresponden a las rutas verificadas en el panel del Tunnel el 30/11/2026. El Business Hub usa Google y una política Access individual. El conector valida el token para la audiencia del Hub y el origen escucha en loopback. Las rutas de Mailpit y Soporte SH se registran como parte del inventario de infraestructura. CiclosBTC tiene además [una ruta separada en DigitalOcean](https://app.raulatienza.com/btc-cycle-lab/).

Configuración histórica registrada en RL-CF-002 para los seis servicios originales (no certifica por extrapolación los valores actuales de CryptoWallet):

- un único Tunnel: `replicant-launch`;
- CNAME proxied para los seis hostnames;
- aplicación Access `self_hosted` independiente por hostname;
- Google como IdP;
- redirección directa al IdP;
- política `Allow` independiente;
- sesión configurada a 24 horas;
- fallback final del Tunnel: `http_status:404`;
- sin reglas `Bypass` como atajo.

No se versionan tokens, secretos OAuth, cookies ni direcciones de correo completas.

## Flujo de una solicitud

1. El usuario abre uno de los hostnames de `thereplicantlab.com`.
2. Cloudflare resuelve DNS y termina HTTPS.
3. Cloudflare Access comprueba si existe una sesión válida.
4. Cuando necesita identidad, Access redirige a Google.
5. Google autentica al usuario y devuelve el resultado a Access.
6. Access evalúa la política de **ese hostname**.
7. Si la política permite el acceso, Cloudflare entrega la petición al Tunnel `replicant-launch`.
8. `cloudflared` en Nexus transporta la petición hasta el origen local correspondiente.
9. Para Cartera, la aplicación exige después Google OIDC interno y PIN de seis cifras antes de mostrar datos.
10. La respuesta vuelve por el mismo camino.

El router no recibe una conexión entrante reenviada hacia Nexus.

## LAN: sin cambios

Cloudflare protege la **ruta externa**, no la LAN. Los accesos locales siguen funcionando por IP/puerto y no requieren Google ni Access.

| Servicio | Acceso LAN |
|---|---|
| App Launch | Nexus, puerto `80` |
| Salones AV | Nexus, puerto `8081` |
| Replicant Lab | Nexus, puerto `8082` |
| Reserva Pistas UTP | Nexus, puerto `8083` |
| Control de Red | Nexus, puerto `8084` |
| Cartera Estratégica | Nexus, puerto `8085`; OIDC interno y PIN |
| Backups Lab | Nexus, puerto `8087` |
| RELATICK-CLAUDE · demo | Nexus, puerto `8088`; sesión de la aplicación |
| RELATICK-CLAUDE · Mailpit | Nexus, puerto `8089`; acceso local |

No se ha implantado DNS local nuevo, HTTPS interno ni cambios generales de binding como parte de RL-CF-002.

## Qué protege y qué no protege

Cloudflare Access protege el **hostname publicado**. No protege automáticamente:

- el acceso LAN directo por IP;
- una URL pública directa de un proveedor externo;
- una aplicación remota solo porque aparezca enlazada desde App Launch;
- otros hostnames que no tengan su propia aplicación/política Access.

Para una aplicación alojada fuera de Nexus hay que diseñar su protección de forma independiente y, cuando sea posible, impedir que la URL directa del origen evite el control de acceso.

## Operación segura de cloudflared

### Consulta

```bash
cloudflared --version
systemctl is-active cloudflared
systemctl is-enabled cloudflared
systemctl show cloudflared -p ActiveState -p SubState

curl -I http://localhost:80/
curl -I https://launch.thereplicantlab.com/
```

### Logs

```bash
sudo journalctl -u cloudflared -n 100 --no-pager
```

Antes de compartir logs, revisar que no contengan valores sensibles.

### Reinicio controlado

```bash
sudo systemctl restart cloudflared
```

El reinicio interrumpe temporalmente el acceso externo. Después deben comprobarse servicio, origen local y al menos un acceso externo autenticado.

### Instalación o revinculación

```bash
sudo apt install cloudflared
sudo cloudflared service install <TUNNEL_TOKEN>
sudo systemctl enable --now cloudflared
```

El token es secreto: se utiliza únicamente mediante el mecanismo seguro de instalación y nunca se documenta ni versiona.

## Validación registrada

- [x] Tunnel remoto sano.
- [x] `cloudflared` activo y habilitado en Nexus.
- [x] Seis hostnames configurados.
- [x] Seis aplicaciones Access independientes.
- [x] Seis políticas sin `Bypass`.
- [x] Cartera validada: Access → OIDC interno → PIN.
- [x] Google acepta el callback de Access; desapareció `redirect_uri_mismatch`.
- [x] Orígenes Nexus responden en LAN.
- [x] Launch autenticado registrado correctamente en Access.
- [x] Router sin port forwarding para esta arquitectura.
- [x] `Apps_Lauch#15` fusionado; enlaces protegidos observados en el catálogo servido el 08/10/2026.
- [ ] Prueba autenticada desde móvil de cada hostname, incluidos Cartera y ambos entornos CryptoWallet.
- [ ] Revisar en panel administrativo las políticas, IdP, sesión y ausencia de Bypass de los nuevos hostnames; no inferirlo solo de HTTP 302.
- [ ] Monitorización y alertas del Tunnel.
- [ ] Procedimiento de recuperación probado después de reinicio controlado.

### Secuencia inicial preservada de Launch

La implantación inicial quedó documentada antes de las ampliaciones posteriores; la referencia a cinco hostnames de esa secuencia es histórica:

1. La versión 2 de la configuración contenía dos reglas idénticas para `launch.thereplicantlab.com`.
2. La versión 3 eliminó la duplicada y conservó una sola ruta hacia `http://localhost:80`.
3. La versión 4 incorporó el estado final de cinco hostnames y el fallback `http_status:404`.

Google aceptó exactamente `https://shy-pine-78cc.cloudflareaccess.com/cdn-cgi/access/callback`. La política inicial se denominó `Allow · Replicant Launch · authorized emails`; la corrección no modificó su decisión `Allow`, prioridad ni reglas de inclusión. Sin sesión, tanto `/` como `/apps.json` devolvieron el mismo HTTP `302` hacia el inicio de sesión de Access.

#### Reversión controlada

- Restaurar la versión previa de ingress solo si retirar la regla duplicada provoca una regresión comprobada.
- Restaurar el nombre anterior de la política sin cambiar decisión, prioridad ni reglas.
- Retirar únicamente el callback añadido si se revierte por completo Access; no alterar otros URI y no copiar secretos OAuth.
- Tras cualquier reversión, comprobar Tunnel, origen LAN y respuestas externas de `/` y `/apps.json`.

## Troubleshooting

| Síntoma | Comprobar primero | Interpretación |
|---|---|---|
| El hostname no resuelve | DNS y CNAME proxied | Problema de publicación/DNS |
| Error 1033 | Estado del Tunnel y `cloudflared` | Cloudflare no encuentra un conector sano |
| Login de Google falla | Callback OAuth y configuración IdP | Problema de identidad, no del origen |
| Access deniega | Política del hostname | La identidad no cumple la regla |
| Access permite pero la app falla | Origen local en Nexus | Fallo de aplicación/origen |
| Funciona en LAN pero no externamente | Access, Tunnel y ruta publicada | No abrir puertos como atajo |
| Una URL directa evita Access | Arquitectura del origen remoto | Proteger dominio propio o cerrar acceso directo |
| Bucle HTTPS/redirección | Hostname, Access y redirecciones del origen | Evitar redirecciones improvisadas |

## Authentik

Authentik + Google **no forma parte del runtime actual**.

Podría ser útil si el Lab evoluciona hacia identidad autocontrolada, grupos/roles complejos, múltiples IdP, aplicaciones fuera de Cloudflare o políticas más avanzadas. A cambio introduce nuevos contenedores, persistencia, backups, actualizaciones, monitorización y disponibilidad.

La arquitectura actual se mantiene deliberadamente más simple:

**Cloudflare Access + Google = solución activa.**

**Authentik = opción futura, no prioridad.**

## Relación con DigitalOcean

Nexus y DigitalOcean cumplen papeles distintos. Cloudflare Tunnel publica servicios del Lab alojados en Nexus; no sustituye automáticamente el VPS ni sus servicios 24×7.

El App Launch de DigitalOcean permanece operativo hasta que exista una auditoría y decisión explícita de retirada, redirección o consolidación.

## Referencias internas

- [Arquitectura](../arquitectura.md)
- [Red · visión general](overview.md)
- [Host · Nexus](../hosts/nexus.md)
- [Aplicación · App Launch](../aplicaciones/app-launch.md)
- [Encargo RL-CF-002](../encargos/RL-CF-002.md)

## CryptoWallet · comprobación 08/10/2026

Producción V1.0 y previa responden mediante hostnames distintos; sin sesión ambas rutas devuelven HTTP 302 hacia Access. Contenedores saludables y orígenes loopback `8516/8517` comprobados en Nexus; cloudflared activo/habilitado. Esta revisión no modifica DNS, ingress, Access o Tunnel ni lee tokens. No se afirma una nueva prueba autenticada móvil ni los parámetros exactos de las políticas sin panel administrativo.

A diferencia de los servicios LAN anteriores, estos orígenes no admiten acceso directo desde la LAN por IP. CryptoWallet no incorpora OIDC/PIN internos en V1.0. [Ficha vigente](../aplicaciones/cryptowallet.md) y [límites V2](../pendientes/cryptowallet.md).


## CryptoWallet · V1.5, evidencia 09/10/2026

La afirmación histórica anterior de ausencia de PIN corresponde solo a V1.0. V1.5 añade **Google OIDC interno activo, PIN interno activo, 24 horas y privacidad inicial ON**. Raúl confirmó manualmente en incógnito Google → PIN → cartera; el agente no repitió la prueba. Cuenta no autorizada, cancelación/error OIDC y recorrido móvil exterior no constan probados. Google como IdP de Access y Google interno de Streamlit son capas distintas; no comparten automáticamente sesión ni secretos.

CW-V15 registra origen productivo healthy y Tunnel activo; el exterior sin sesión sigue devolviendo 302 hacia Access. Raúl confirmó manualmente el recorrido autorizado en incógnito; cuenta no autorizada, cancelación/error OIDC y recorrido móvil exterior no constan probados y se aceptan como límites. No se modifican DNS, políticas, ingress, Tunnel ni puertos para este cierre documental. [Ficha](../aplicaciones/cryptowallet.md) · [Límites](../pendientes/cryptowallet.md).
