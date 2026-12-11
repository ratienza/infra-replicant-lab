# TRL-VPN · Pruebas y recuperación

[Arquitectura V2](../arquitectura-v2.md) · [Alta y reglas](../red/trl-vpn.md) · [Autenticación SSH](trl-vpn-ssh.md)

## Comprobación rápida después de meses sin usarlo

En Terminal del Mac, sustituir la dirección de ejemplo por la del [servidor](../hosts/nexus.md). Confirmar que corresponde al equipo previsto. Estas órdenes consultan la configuración y prueban TCP sin cambiar el estado de WARP.

```bash
DESTINO=192.0.2.10
date '+%Y-%m-%d %H:%M:%S %z'
warp-cli status
route -n get "$DESTINO"
route -n get default
ssh -G raul@nexus | grep -E '^(hostname|user|port|identityfile|userknownhostsfile) '
```

Si la ruta concreta pasa por la interfaz virtual esperada, probar `nc -vz -G 5 "$DESTINO" 22`. Una vez verificada la clave del servidor e instalada la identidad, comprobar `ssh raul@nexus 'hostname -s && whoami'`. Si algo falla, conservar la hora del intento y localizar la primera comprobación que cambió.

## 15 · Conectar el cliente

Consultar primero el estado actual. Si está desconectado y procede iniciar la sesión del piloto, ejecutar en el Mac:

```bash
warp-cli connect
warp-cli status
```

Esperar a que figure conectado y con red saludable. El mensaje de éxito de la orden de conexión solo confirma la solicitud. El cliente puede afectar a otras sesiones del mismo Mac. Revisar quién está utilizando el dispositivo antes de cambiarlo.

## 16 y 17 · Identificar la interfaz y la ruta

```bash
ifconfig
netstat -rn -f inet
route -n get "$DESTINO"
route -n get default
scutil --dns
```

| Observación | Interpretación |
| --- | --- |
| Interfaz física con IP local | Dirección que puede cambiar al cambiar de Wi-Fi. |
| Interfaz virtual `utunN` | El número puede cambiar. Consultar el campo `interface` de la ruta concreta y comprobar el perfil WARP. |
| Ruta de host por la interfaz virtual | Se ha seleccionado el destino privado. Una ruta más específica prevalece sobre la ruta por defecto para ese destino. |
| Salida habitual por la interfaz física | El resto del tráfico ordinario sigue su camino. Pueden coexistir rutas por defecto con distinto ámbito. |
| Resolutores del sistema | En el modo del piloto, comparar los de la misma red antes y después de conectar. No publicar los dominios internos. |

Conservar también una medición tras el cambio de Wi-Fi. Si hay varias VPN, una interfaz `utun` por sí sola no identifica al proveedor. Comparar el perfil y correlacionar el intento con Gateway.

## 18 · Control negativo

Desde una red externa, confirmar que se prueba la IP privada por WARP. Usar solo el puerto de control autorizado del proyecto. En TRL se probó el origen web 8081 desde el navegador y se observó un reinicio de la conexión. La comprobación de transporte equivalente desde Terminal es:

```bash
nc -vz -G 5 "$DESTINO" 8081
```

En **Zero Trust → Insights & Logs → Logs → Network**, acotar la ventana por hora y zona, destino, puerto, protocolo y equipo. Abrir el evento y confirmar acción **Block** y la política de cierre. Un tiempo de espera sin registro no demuestra el bloqueo. Si el puerto conecta, detener el ensayo, revisar si el tráfico sale por LAN y comprobar precedencia y destino en Gateway.

## 19 · Control positivo

```bash
nc -vz -G 5 "$DESTINO" 22
```

En el `nc` de macOS, `-v` informa del resultado, `-z` prueba la apertura sin enviar datos de aplicación y `-G 5` limita a cinco segundos el establecimiento TCP. Confirmar **succeeded** y correlacionar con **Allow**, el identificador de dispositivo, el puerto y la regla de excepción. No extrapolar las opciones de macOS a Linux. Consultar `man nc` en la máquina utilizada.

## 20 · Observar la identidad ofrecida

```bash
ssh-keyscan -T 5 -t ed25519 "$DESTINO" | ssh-keygen -lf -
```

`-T` limita la espera del escaneo y `-t` pide el tipo de clave. La tubería entrega la salida a `ssh-keygen`, que imprime la huella leída de la entrada estándar. Si no recibe una clave, ejecutar primero el escaneo solo y revisar conectividad y algoritmo. La confianza se establece por el [procedimiento independiente de SSH](trl-vpn-ssh.md).

## Localizar la primera capa que falla

| Indicio | Siguiente comprobación | Evitar |
| --- | --- | --- |
| WARP desconectado o perfil inesperado | Perfil del cliente, nombre de equipo, etiqueta, correo y prioridad | Reinscribir a ciegas |
| Conectado pero salida por Wi-Fi para Nexus | Modo Include, IP, máscara, cliente actualizado y otras VPN | Ampliar a toda la LAN |
| `Operation not permitted` inmediato | Repetir desde Terminal y comparar el mismo destino, hora y entorno. Revisar permisos locales y si hubo evento en Gateway | Atribuirlo automáticamente a la Wi-Fi o abrir puertos |
| `Operation timed out` | Comparar ruta y logs. Si Gateway permite, revisar conector, escucha y filtrado en destino | Considerar el timeout una prueba de política |
| `Connection refused` o reset | Identificar si respondió un intermediario o el origen. Revisar Gateway y servicio | Suponer que el servidor está caído |
| `ping` sin respuesta | ICMP quedó desactivado. Utilizar TCP 22 | Cambiar el proxy global como primera medida |
| `Could not resolve hostname nexus` | Comparar `ssh -G nexus` con la IP del servidor | Esperar que el alias SSH configure DNS para otras aplicaciones |
| `(stdin) is not a public key file` | Revisar la salida de `ssh-keyscan` antes de la tubería | Guardar una salida vacía o desconocida |
| Cambio de clave del host | Detenerse, contrastar en consola y comprobar una posible reinstalación | Borrar la clave conocida para silenciar el aviso |
| `Permission denied (publickey)` | Comprobar usuario remoto, identidad efectiva, clave pública y permisos de archivos | Cambiar rutas o copiar la clave privada |
| SSH funciona en Terminal pero falla en Work | Probar desde el proceso real y distinguir acceso a red, ficheros, agente y frase de paso | Dar por validada la automatización |
| Docs abre por HTTPS pero falla el puerto de origen | Validar nombre protegido y consultar el origen desde Nexus | Añadir el puerto de Docs a la excepción SSH |

## Cierre y pruebas de aislamiento

1. Cerrar primero las sesiones SSH del ensayo. Mantener una vía alternativa si se va a intervenir.
2. Cuando proceda finalizar la conexión manual, ejecutar `warp-cli disconnect` y consultar `warp-cli status`.
3. Repetir `route -n get "$DESTINO"` y `netstat -rn -f inet`. La ruta de host de WARP debe desaparecer. Puede quedar la ruta por defecto o una ruta LAN. No probar credenciales contra una IP ambigua.
4. Si la red externa está identificada y no hay colisión, repetir el control TCP 22. Conservar evidencia de conexión, desconexión y cierre del camino privado. Un inicio SSH previo podría reutilizar una sesión existente, por eso se usa una conexión TCP nueva.
5. Con el cliente desconectado, ensayar por separado el cambio de usuario de macOS, reposo y vuelta a otra Wi-Fi. Comprobar si la sesión personal afecta al perfil profesional. Registrar los resultados antes de extender el piloto.

## Revocar y recuperar

**Equipo extraviado.** Desde una consola independiente, desactivar su excepción de red dejando vigente la denegación. Revocar su inscripción, retirar exclusivamente la clave pública afectada en la cuenta remota y revisar sesiones activas. La revocación de acceso futuro no acredita el cierre de sesiones ya establecidas. Revisar logs y probar con una conexión nueva.

**Sustitución del Mac.** Inscribir el equipo nuevo, contrastar los tres identificadores, asignar la etiqueta y generar otra pareja de claves. Autorizar el ID nuevo expresamente. Verificar de nuevo el servidor y las pruebas positiva y negativa. Retirar el acceso antiguo y documentar la fecha.

**Caída del túnel.** Desde consola local, consultar `systemctl is-active cloudflared` y `journalctl -u cloudflared --since "15 minutes ago" --no-pager` si se ejecuta como servicio de sistema. Revisar salud y réplicas en Cloudflare y seguir la [guía del conector](../red/cloudflare-tunnel.md). Proteger la salida de los registros. Un reinicio puede cortar también las aplicaciones web.

**Retirada planificada del piloto.** Confirmar acceso de recuperación, desconectar el cliente y retirar primero la ruta privada específica una vez comprobado que no depende de ella otro servicio. Retirar la excepción, revisar posibles rutas alternativas y después retirar la denegación exclusiva del piloto si ya no es necesaria. Retirar perfil y etiqueta, revocar la inscripción y la clave dedicada si se abandona el acceso. Conservar el túnel web, las rutas de sistema y las demás políticas. Verificar los nombres HTTPS, la LAN y el cierre del acceso privado desde fuera.

[Ensayo de publicación y evidencias](trl-vpn-nexus.md) · [Resultados del piloto](../cambios/2026-12-11.md)
