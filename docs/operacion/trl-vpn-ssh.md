# TRL-VPN · Identidad y SSH desde macOS

[Mapa V2](../arquitectura-v2.md) · [Conectividad previa](trl-vpn-diagnostico.md) · [Acceso local desde Replicant](ssh.md)

**Puntos 21 a 25.** Procedimiento para completar el piloto. La clave del servidor identifica a Nexus ante el Mac. La clave de usuario identifica al operador ante Nexus. Se comprueban en sentidos opuestos y pertenecen a máquinas distintas.

| Elemento | Dónde se guarda | Función |
| --- | --- | --- |
| Clave del servidor | En Nexus, bajo `/etc/ssh` | El servidor demuestra que posee su parte privada. Solo se consulta la parte pública. |
| `known_hosts_nexus_trl` | Cuenta local del Mac | Asocia la IP con la clave del servidor verificada previamente. |
| `id_ed25519_nexus_trl` | Exclusivamente en el Mac | Firma la prueba del usuario. Mantener cifrada con frase de paso. |
| `id_ed25519_nexus_trl.pub` | Mac y registro autorizado del servidor | Parte pública que puede autorizarse en la cuenta remota. |
| `~/.ssh/authorized_keys` | Cuenta del usuario en Nexus | Relación de claves públicas aceptadas para esa cuenta, salvo configuración personalizada. |
| `~/.ssh/config` | Cuenta local del Mac | Define destino, usuario, algoritmo, clave y política del alias. |

## 21 · Generar una identidad dedicada

**En el Mac**, usar la sesión ordinaria del operador, sin elevar privilegios. Leer los comandos de cada bloque antes de ejecutarlos. Ante enlaces simbólicos inesperados, propietarios ajenos o archivos preexistentes, detenerse y revisar. No sobrescribir una identidad existente.

```bash
id -un
ls -ld "$HOME/.ssh"
umask 077
mkdir -p "$HOME/.ssh"
chmod 700 "$HOME/.ssh"
CLAVE="$HOME/.ssh/id_ed25519_nexus_trl"
ls -l "$CLAVE" "$CLAVE.pub"
```

Si no existe ninguno de los dos archivos, generar la pareja y escribir una frase de paso en el diálogo local. Si solo existe uno, investigar y recuperar la pareja antes de seguir.

```bash
ssh-keygen -t ed25519 -a 100 -f "$CLAVE" -C "ReplicantLab-Mac-Nexus"
ssh-keygen -lf "$CLAVE.pub"
```

`-t` elige el algoritmo. `-a` configura las rondas de derivación para proteger el archivo privado con la frase de paso. `-f` fija el nombre para no confundirlo con las identidades de otros proyectos. `-C` añade un comentario reconocible. Anotar la huella pública del Mac en el registro privado.

## 22 · Autenticar primero al servidor

**En la consola de Nexus o en una sesión previamente verificada**, ejecutar:

```bash
hostname -s
ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub
```

Guardar la huella SHA256 por ese canal independiente. **En el Mac**, con WARP conectado, sustituir la IP de ejemplo por la del [servidor](../hosts/nexus.md). Capturar una sola vez la clave presentada y calcular la huella sobre esa misma captura.

```bash
DESTINO=192.0.2.10
CONOCIDOS="$HOME/.ssh/known_hosts_nexus_trl"
CANDIDATA="$(mktemp "$HOME/.ssh/nexus-candidata.XXXXXXXX")"
ssh-keyscan -T 5 -t ed25519 "$DESTINO" > "$CANDIDATA"
ssh-keygen -lf "$CANDIDATA"
```

Comparar **todos** los caracteres de la huella y el tipo de clave con la consola de Nexus. La huella que se compara es la del servidor, distinta de la obtenida en el punto 21. Dos cálculos sobre una misma clave capturada por la red no constituyen una segunda fuente de confianza.

!!! warning "Punto de parada"
    Si falta la consola de confianza, el resultado está vacío, aparecen varias claves o hay discrepancia, no continuar. Comprobar la ruta, la identidad de la VM y si hubo rotación. No aceptar una clave desconocida ni desactivar la comprobación estricta.

Solo tras confirmar la coincidencia, guardar la captura verificada. El siguiente bloque evita reemplazar un archivo existente. Si ya existe, cotejarlo con la consola y verificar que contiene la dirección correcta.

```bash
if [ -e "$CONOCIDOS" ] || [ -L "$CONOCIDOS" ]; then
    ssh-keygen -F "$DESTINO" -f "$CONOCIDOS" -l
elif [ "$(wc -l < "$CANDIDATA")" -eq 1 ] &&
     awk -v ip="$DESTINO" 'NF == 3 && $1 == ip && $2 == "ssh-ed25519" {ok=1} END {exit !ok}' "$CANDIDATA"; then
    mv -n "$CANDIDATA" "$CONOCIDOS"
    chmod 600 "$CONOCIDOS"
    ssh-keygen -F "$DESTINO" -f "$CONOCIDOS" -l
fi
```

Verificar el resultado y retirar solo la captura temporal que se haya creado para este ensayo si quedó sin mover. Una huella es un resumen y no sustituye a la línea completa de clave pública que necesita OpenSSH.

## 23 · Añadir el alias

Revisar el archivo de configuración antes de editar. Guardar una copia privada si existe. En `~/.ssh/config`, integrar una única sección específica antes de las reglas generales que pudieran fijar esas opciones. Conservar otras secciones e inclusiones. Sustituir `192.0.2.10` por la IP real sin máscara y adaptar la cuenta si se reutiliza el ejemplo.

```text
Host nexus
    HostName 192.0.2.10
    User raul
    Port 22
    IdentityFile ~/.ssh/id_ed25519_nexus_trl
    IdentitiesOnly yes
    HostKeyAlgorithms ssh-ed25519
    StrictHostKeyChecking yes
    UserKnownHostsFile ~/.ssh/known_hosts_nexus_trl
    ConnectTimeout 10
    ForwardAgent no
```

- **Host** selecciona el alias. **HostName**, **User** y **Port** resuelven el destino real. El alias pertenece a OpenSSH y no modifica DNS ni la tabla de nombres de macOS.
- **IdentityFile** apunta a la clave privada local. **IdentitiesOnly** restringe las candidatas a las configuradas. Revisar todas las líneas efectivas si existen reglas globales.
- **HostKeyAlgorithms**, **StrictHostKeyChecking** y **UserKnownHostsFile** seleccionan el algoritmo y exigen una clave ya verificada.
- **ConnectTimeout** limita la espera inicial en segundos. **ForwardAgent no** evita reenviar el agente del Mac a Nexus.

```bash
chmod 600 "$HOME/.ssh/config"
for alias_ssh in nexus raul@nexus; do
    ssh -G "$alias_ssh" | grep -E '^(user|hostname|port|identityfile|identitiesonly|stricthostkeychecking|userknownhostsfile|forwardagent) '
done
```

Comprobar ambos destinos sin iniciar sesión. Si aparece `hostname nexus` en lugar de la dirección, revisar el archivo, la cuenta local y los bloques aplicados. La opción `-G` de SSH imprime configuración. En el `nc` de macOS esa letra tiene otra función.

## 24 · Autorizar únicamente la clave pública

Preferir una sesión previamente verificada con la cuenta remota correcta. Transferir únicamente el archivo terminado en `.pub` por el canal autorizado. Confirmar su huella en Nexus con `ssh-keygen -lf` y contrastarla con el punto 21. Revisar `authorized_keys` y añadir la línea pública completa una sola vez, respetando todas las demás entradas, sus restricciones y el propietario de la cuenta. El directorio debe ser de uso exclusivo del usuario y el archivo debe quedar protegido, habitualmente con modos 700 y 600 respectivamente.

Si el servidor ya permite acceso con contraseña, la clave de host está verificada y existe `ssh-copy-id` en el Mac, se puede instalar la identidad pública con:

```bash
ssh-copy-id -i "$HOME/.ssh/id_ed25519_nexus_trl.pub" raul@nexus
```

Introducir cualquier credencial solo en el diálogo local correspondiente. Si se rechaza el acceso, volver a la sesión de confianza. Mantener la política de autenticación de Nexus. No copiar una clave privada de Windows ni habilitar contraseñas para salir del paso.

## 25 · Validar sin reutilizar una sesión abierta

```bash
ssh -o ControlPath=none -o PreferredAuthentications=publickey raul@nexus 'hostname -s && whoami'
ssh -o ControlPath=none -o PreferredAuthentications=publickey nexus 'hostname -s && whoami'
```

Ambas pruebas deben devolver el nombre corto esperado y la cuenta autorizada. Mantener la sesión de rescate hasta verificar la segunda conexión. Anotar fecha y origen. Para una automatización, repetir desde la propia herramienta con `-o BatchMode=yes` si la identidad ya está disponible de forma segura en su contexto. Un proceso no interactivo no podrá pedir la frase de paso. No almacenar la frase ni eliminarla para automatizar.

**Siguiente ensayo** · [Publicar la documentación por la VPN](trl-vpn-nexus.md).

[Manual de ssh-keyscan](https://man.openbsd.org/ssh-keyscan.1) · [Opciones de ssh_config](https://man.openbsd.org/ssh_config.5) · [Manual de ssh-keygen](https://man.openbsd.org/ssh-keygen.1)
