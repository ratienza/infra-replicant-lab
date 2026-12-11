# TRL-VPN · Configuración desde cero

[Mapa V2](../arquitectura-v2.md) · [Pruebas por capas](../operacion/trl-vpn-diagnostico.md) · [SSH en macOS](../operacion/trl-vpn-ssh.md)

**Puntos 1 a 14 del piloto.** Para revisar una instalación existente, abrir sus fichas en modo de consulta. No duplicar rutas, perfiles ni políticas. Para un proyecto nuevo, mantener WARP desconectado durante la preparación y activar la ruta privada al final.

## Ficha previa

En un registro privado anotar organización, correo autorizado, ID del dispositivo, ID de registro, ID del perfil, etiqueta, IP del servidor, nombre del túnel, políticas y posición. Conservar también una vía de recuperación y el estado anterior. En Git solo se utilizan ejemplos. Las rutas de administración y el nombre del túnel de referencia figuran en las fichas del laboratorio.

| Dato de ejemplo | Cómo obtener el valor que corresponde |
| --- | --- |
| `192.0.2.10` | Dirección de documentación, sin servicio real. Sustituir por la IPv4 de la ficha del [host Nexus](../hosts/nexus.md), confirmada desde la consola del servidor. |
| `192.0.2.10/32` | La misma dirección con máscara de un solo host. Solo se usa el sufijo en los campos de red que aceptan CIDR. |
| `operador@example.invalid` | Correo exacto con el que se inscribe el usuario en la organización. |
| `proyecto=mac-piloto` | Par clave y valor que selecciona el perfil. Elegir una etiqueta reservada al proyecto. |
| `nexus` | Alias local del cliente SSH. La resolución de nombres de otras aplicaciones se gestiona aparte. |

## 1 · Inventariar el estado inicial

1. Abrir la organización correcta en el [panel de Cloudflare](https://dash.cloudflare.com/). Identificar el nombre de equipo de Zero Trust y revisar las reglas de inscripción y proveedores de identidad.
2. En la lista de túneles, comprobar que el conector existente está saludable, anotar sus réplicas y conservar el inventario de hostnames, orígenes y políticas Access. El piloto partió de un único conector operativo. La guía de [publicación externa](cloudflare-tunnel.md) cubre el alta o recuperación previa del túnel.
3. En **Networking → Routes**, buscar la dirección objetivo. Revisar rutas más amplias, redes virtuales, solapamientos y posibles rutas más específicas. Conservar las entradas de sistema.
4. En Nexus, mediante una sesión ya verificada, confirmar el destino con `ip -br address`, el servicio con `systemctl is-active ssh` y la escucha con `ss -lnt 'sport = :22'`. Si no hay consola, anotar esa limitación. No modificar el cortafuegos para compensar una ruta ausente.

## 2 · Preparar el Mac

Desde la cuenta de trabajo en Terminal, guardar como referencia local la interfaz, el destino y la ruta por defecto. Sustituir la IP de ejemplo antes de probar.

```bash
DESTINO=192.0.2.10
sw_vers
uname -m
ssh -V
ifconfig
netstat -rn -f inet
route -n get "$DESTINO"
route -n get default
ls -ld "$HOME/.ssh"
```

Si no existe el directorio SSH, aún no hay configuración en esa ruta. Revisar si hay otros clientes VPN, si la red visitada utiliza el mismo destino y si el Mac está gestionado por otra organización. Una subred coincidente puede enviar un intento sin VPN a un equipo local distinto.

## 3 · Instalar el cliente

Descargar [Cloudflare One Client para macOS](https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/download/#macos). Verificar la firma del paquete original con `pkgutil --check-signature` seguido de la ruta del paquete y comprobar el editor antes de instalar. Completar el asistente de macOS y revisar los permisos solicitados para la extensión de red. Conservar el instalador o su evidencia de verificación en el registro privado.

```bash
warp-cli --version
warp-cli status
warp-cli settings
```

La primera orden identifica el cliente, la segunda consulta su estado y la tercera muestra los ajustes efectivos. No publicar la salida íntegra. En el piloto se comprobaron los binarios instalados y no se conservó el paquete original para repetir esa verificación.

## 4 · Registrar o reconocer una inscripción

En el primer inicio elegir el acceso de la organización Zero Trust, introducir su nombre de equipo, autenticarse en el navegador y volver al cliente. La ubicación exacta de ese asistente depende de la versión. En las versiones con menú clásico se accede por **Preferences → Account → Login with Cloudflare Zero Trust**.

En la interfaz española observada en el Mac, abrir la ventana de WARP y pulsar **Perfil** en la barra izquierda, debajo de **Configuración**. Leer **Información de la cuenta → Nombre del equipo** y **Información del dispositivo**.

| Campo visible | Uso |
| --- | --- |
| ID del dispositivo | Identifica el equipo seleccionado por la política de red. |
| ID de registro | Identifica la inscripción del cliente. Mantenerlo separado aunque coincida con el anterior. |
| Perfil del dispositivo | Permite contrastar la configuración que el agente ha recibido. |

Si aparecen **Volver a autenticar** y **Cerrar sesión**, la inscripción ya existe. Para inspeccionarla basta leer la pantalla. Conservar la sesión. La configuración de Split Tunnel se consulta en **Configuración → Split Tunnel → Ver**.

## 5 · Asignar la etiqueta

En **Zero Trust → Team & Resources → Devices**, localizar el Mac por nombre y contrastar el ID con el del cliente. En **Tags**, añadir la clave y el valor en sus campos correspondientes. Guardar y volver a abrir la ficha. No asignar la etiqueta en bloque a toda la organización.

## 6 · Crear un perfil separado

En **Devices → Device profiles → General profiles** crear el perfil del piloto. Elegir un nombre reconocible y combinar mediante **AND** el correo exacto de inscripción y la etiqueta del dispositivo. Guardar. Comprobar el orden respecto de perfiles más amplios y qué perfil resulta efectivo. Mantener el predeterminado y las reglas de otros equipos.

## 7 · Definir el comportamiento

| Opción | Valor del piloto | Comprobación o consecuencia de cambiarlo |
| --- | --- | --- |
| Service mode | Traffic only | En el servicio aparece como `TunnelOnly`. El DNS lo gestiona el sistema. |
| Protocolo | MASQUE | Comprobar el protocolo efectivo del cliente. Un cambio afecta al transporte entre equipo y Cloudflare. |
| Conexión y reconexión automáticas | Desactivadas | La desconexión manual debe mantenerse. |
| Bloqueo del interruptor | Desactivado | El operador puede desconectar WARP. |
| Split Tunnels | Include IPs and Domains | Capturar solo destinos elegidos más las rutas internas del cliente. |

## 8 · Incluir una única IP

En el perfil, **Configure → Split Tunnels → Include IPs and Domains → Manage → IP Address**. Introducir `192.0.2.10/32` con la IP del proyecto y pulsar **Save destination**. Revisar la lista completa tras guardar. En modo Exclude la misma entrada tendría el efecto opuesto.

- `/32` representa una IPv4. `/24` abarca 256 direcciones y ampliaría el alcance.
- Las entradas técnicas que aporta el cliente se conservan. No añadir una ruta por defecto para resolver problemas de un destino.
- El servicio de destino se limita en la política de red. El perfil selecciona direcciones.

## 9 · Revisar el proxy de Gateway

En **Zero Trust → Traffic controls → Traffic settings → Allow Secure Web Gateway to proxy traffic** comprobar los protocolos. En la revisión TCP y UDP ya estaban habilitados e ICMP deshabilitado. Se mantuvieron así. El cambio de estos controles puede afectar a otras políticas y equipos. Para este piloto se usa TCP y se diagnostica con `nc`.

## 10 y 11 · Construir dos reglas de red

En **Traffic controls → Firewall policies → Network**, revisar primero las reglas existentes. Para una instalación nueva sin ruta publicada, preparar la denegación de destino y la excepción antes de activar la ruta. Si el destino ya tiene usuarios, inventariar dependencias y programar la intervención. Una denegación amplia puede interrumpirlos.

En **Add a policy** introducir nombres diferenciados para la excepción y el bloqueo. En la excepción combinar todos los criterios con **AND**.

| Selector | Regla de acceso | Regla de cierre |
| --- | --- | --- |
| Destination IP | IP del host | La misma IP |
| Protocol | TCP | Sin restringir a un protocolo |
| Destination Port | 22 | Sin restringir a un puerto |
| User Email | Correo del operador | Cualquier identidad |
| Device ID | UUID del Mac inscrito | Cualquier equipo |
| Action | Allow | Block |

Seleccionar el dispositivo registrado por su ID. Copiar el UUID del perfil en este campo impediría que coincidiera la regla. La condición de puerto autoriza TCP 22, sin comprobar por sí sola el software que escucha.

## 12 · Ordenar y revisar

La excepción específica debe preceder al bloqueo del destino. Inspeccionar también las reglas anteriores que puedan capturar la solicitud. En el piloto ya existía una regla general desactivada y se conservó su estado. No deshabilitar políticas corporativas al reproducir el ejemplo. Revisar juntos el destino, el protocolo, las cinco condiciones y la acción de cada regla antes de publicar la ruta.

## 13 · Vincular el destino al túnel

Desde **Networking → Routes → Create route → Tunnel CIDR**, indicar la misma IPv4 con `/32`, elegir el conector existente y verificar la red virtual correspondiente. Guardar y comprobar la fila resultante. No crear un hostname público para SSH, otro nodo Mesh o una red más amplia. Los orígenes de las aplicaciones web se conservan.

## 14 · Simular y contrastar

Usar el simulador de rutas con la IP del servidor y una IP vecina sin servicio asignado al piloto. La primera debe seleccionar el túnel esperado. La segunda debe quedar fuera de esta ruta. Si existe otro prefijo coincidente, identificarlo antes de seguir. La simulación no comprueba el puerto ni la identidad. Comparar hostnames y orígenes con el inventario inicial y comprobar en el Mac que ha recibido el perfil.

## Añadir Docs a la ruta privada

En Zero Trust, añade sobre el bloqueo del destino una regla de red `Allow` con las mismas condiciones de IP de destino, protocolo TCP, identidad y Device ID de la excepción SSH. Cambia el puerto de destino a TCP 8082. Comprueba el orden de las dos excepciones y del bloqueo. La misma ruta individual transporta ambos servicios.

Activa WARP desde una red externa. Abre `http://192.168.18.220:8082/arquitectura-v2/` y correlaciona el permiso de TCP 8082 en Gateway. Verifica también el bloqueo de TCP 8081 para este piloto. Repite el patrón cuando publiques nuevos servicios privados, usando su puerto, protocolo y audiencia autorizada.

**Continuar con las [pruebas 15 a 20](../operacion/trl-vpn-diagnostico.md).**

## Referencias de configuración

[Etiquetas de dispositivos](https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/) · [Split Tunnels](https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/configure/route-traffic/split-tunnels/) · [Selectores de dispositivo](https://developers.cloudflare.com/cloudflare-one/traffic-controls/device-attributes/) · [Reglas de red](https://developers.cloudflare.com/cloudflare-one/traffic-controls/network-policies/) · [Rutas](https://developers.cloudflare.com/cloudflare-one/networks/routes/add-routes/)
