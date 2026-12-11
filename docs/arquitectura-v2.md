# Arquitectura V2 · TRL-VPN

**11 de diciembre de 2026 · Piloto de administración remota de Nexus**

El Mac autorizado verificó SSH por TCP 22 mediante WARP desde una red externa. En un ensayo posterior desde la red móvil, el navegador consultó Docs por TCP 8082. Gateway registró el permiso de ambos servicios y el bloqueo del puerto de control 8081. Se verificaron la identidad SSH de Nexus, el inicio de sesión con una clave dedicada y la conexión SSH de la app de Codex.

[Arquitectura V1](arquitectura.md) · [Configurar la red](red/trl-vpn.md) · [Configurar SSH](operacion/trl-vpn-ssh.md) · [Diagnóstico y recuperación](operacion/trl-vpn-diagnostico.md) · [Ensayo de publicación](operacion/trl-vpn-nexus.md)

## Qué versión reutilizar

| Necesidad de otro proyecto | Diseño que conviene consultar |
| --- | --- |
| Publicar una aplicación web con autenticación por nombre y mantener administración local | V1. Conservar la publicación HTTPS y las políticas de Access por aplicación. |
| Administrar un host remoto desde un equipo inscrito, con acceso limitado a servicios autorizados | V2. Añadir WARP, enrutamiento privado, Gateway y autenticación propia del servidor. |
| Interconectar dos redes o permitir que el servidor inicie conexiones hacia los clientes | Exige un diseño adicional. Este piloto solo ensaya conexiones iniciadas desde el Mac. |

La [V1](arquitectura.md) mantiene su dirección, diagramas, inventario y supuestos originales. La V2 amplía el plano de administración. La [red física](red/overview.md), los destinos de ejecución y el modelo de [publicación web](red/cloudflare-tunnel.md) siguen siendo independientes del cliente WARP.

## Mapa del sistema

```mermaid
flowchart TD
    web["Navegador externo"] --> access["Access por nombre y Google"]
    mac["Mac de administración"] --> split{"Destino incluido"}
    split -->|Otros destinos| lan["Salida de la red local"]
    split -->|Nexus| warp["WARP por MASQUE"]
    warp --> gate{"Gateway"}
    gate -->|Denegar| stop["Registro de bloqueo"]
    gate -->|Permitir TCP 22 y 8082| route["Ruta privada de un host"]
    route --> tunnel["Túnel replicant-launch"]
    access -->|Web autorizada| tunnel
    tunnel --> connector["cloudflared en Nexus"]
    connector --> origin["Origen web correspondiente"]
    connector --> docs["Docs por IP privada"]
    connector --> ssh["Servidor OpenSSH"]
    ssh -->|Usuario autenticado| shell["Sesión de administración"]
```

Las flechas siguen la solicitud. El conector establece la conexión de transporte **desde Nexus hacia Cloudflare**. Compartir conector no fusiona los controles. La entrada HTTPS de una aplicación usa la política de su nombre. Los accesos privados por IP pasan por Gateway. SSH exige además la autenticación de OpenSSH.

| Plano | Componentes | Límite del cambio |
| --- | --- | --- |
| Infraestructura | Replicant, Hyper-V, máquina virtual Nexus y red doméstica | El host físico y la VM deben seguir operativos. La sesión interactiva en Windows y Desktop Commander no intervienen en el trayecto. |
| Entrega | GitHub, revisión, comprobaciones, imágenes y Compose | Una revisión en GitHub no actualiza la imagen en ejecución. |
| Servicios | Nexus, DigitalOcean, Cloud Run y Firebase | El piloto añade una ruta hacia el host Nexus. |
| Navegación web | App Launch, Docs, Hub y orígenes web | Launch enlaza servicios. Docs dispone de una vía HTTPS protegida y una vía privada por IP. |
| Administración | WARP, Gateway, ruta privada, conector y OpenSSH | El piloto cubre el Mac verificado y los servicios aprobados. Cada cliente adicional requiere validación propia. |

## Seguir una conexión desde el teclado

```mermaid
sequenceDiagram
    participant M as Mac
    participant W as WARP
    participant G as Gateway
    participant C as Conector
    participant N as OpenSSH
    M->>M: Resolver alias y seleccionar identidad
    M->>W: Abrir TCP hacia el destino
    W->>G: Enviar por el túnel del cliente
    alt Coinciden identidad, dispositivo y servicio
        G->>C: Elegir ruta privada
        C->>N: Abrir conexión al servicio
        N-->>M: Presentar la clave del servidor
        M->>M: Comparar con la clave verificada
        M->>N: Probar posesión de la clave de usuario
        N-->>M: Devolver sesión si está autorizada
    else Tráfico denegado
        G-->>M: Interrumpir y registrar
    end
```

El intercambio de SSH es lógico de extremo a extremo. Las respuestas vuelven por el trayecto establecido. El conector abre la conexión TCP al origen, por lo que la IP observada por el servidor puede corresponder al conector. Para atribuir una sesión, correlacionar hora, usuario y huella de clave del registro SSH con el dispositivo y la regla de Gateway. No deducir la identidad del Mac de una IP de origen.

### Tres decisiones sobre una misma dirección

| Punto de control | Pregunta que responde | Síntoma si falta |
| --- | --- | --- |
| Perfil del cliente y Split Tunnels | ¿Debe el sistema enviar esta IP a WARP? | La consulta de ruta utiliza la interfaz de la LAN. |
| Regla de red de Gateway | ¿Puede esta identidad desde este equipo usar el servicio? | Aparece un evento de bloqueo con su política. |
| Tabla de rutas privada | ¿Qué conector llega al destino? | El simulador no encuentra el túnel esperado. |

Después de esas tres decisiones todavía hay que verificar el servidor y demostrar la identidad del usuario de Ubuntu. Un puerto abierto solo acredita transporte.

### Direcciones que conviven en el Mac

La IP de la Wi-Fi pertenece a la red visitada. El cliente recibe una IP virtual del espacio de dispositivos de Cloudflare, por defecto `100.96.0.0/12`. El servidor mantiene su dirección de la LAN. Una ruta IPv4 `/32` selecciona un único destino, sin extender el dominio de difusión ni solicitar al DHCP doméstico otra dirección para el Mac.

La etiqueta **Cloudflare Mesh** de una ruta de sistema identifica un espacio de direcciones. El dato que determina el camino del piloto es el conector elegido para la ruta de Nexus, de tipo **Tunnel CIDR**. No se instaló un nodo Mesh adicional. La red Wi-Fi Mesh doméstica pertenece a otra capa.

## Límites y fallos compartidos

- Una caída del conector común puede afectar simultáneamente al SSH privado y a los nombres HTTPS que usan ese túnel. Mantener acceso de recuperación por consola o LAN.
- Una exclusión o un fallo de WARP afecta al camino privado del Mac. Un nombre web puede seguir funcionando.
- El modo de inclusión deja el tráfico ordinario fuera de estas reglas de Gateway. Un bloqueo de Gateway no protege accesos alternativos desde la LAN.
- Docs por IP privada exige WARP y el permiso específico de Gateway. El nombre HTTPS de Docs utiliza su política de Cloudflare Access.
- La identidad de la cuenta en WARP, la sesión local de macOS, el entorno de ejecución de un agente, el usuario de Ubuntu y las credenciales de GitHub tienen permisos separados. Una prueba válida en una Terminal no acredita acceso desde otra aplicación.

## Publicar y trabajar en Nexus

Con WARP conectado, usa `ssh raul@nexus` en Terminal. En la app de Codex, selecciona **Nexus** como conexión SSH y abre la carpeta del proyecto que debe ejecutarse en el servidor. El [procedimiento operativo](operacion/trl-vpn-nexus.md) incluye comprobaciones de identidad, sesión y sandbox.

Al publicar un servicio en Nexus, registra sus puertos y protocolos, aplica el permiso de acceso privado correspondiente y prueba el recorrido desde una red externa con un equipo autorizado. Comprueba también un destino de control que deba quedar bloqueado. Una aplicación ligada a loopback necesita un origen privado adecuado antes de poder probarla por IP.

## Referencias

[Direcciones del cliente](https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/configure/device-ips/) · [Conectores y dirección de origen](https://developers.cloudflare.com/cloudflare-one/networks/connectivity-options/) · [Cloudflare Mesh](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-mesh/concepts/) · [Registro del piloto](cambios/2026-12-11.md)
