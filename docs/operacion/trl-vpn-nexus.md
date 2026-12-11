# TRL-VPN · Primera publicación en Nexus

**Procedimiento para un despliegue remoto.** Con el Mac en una red externa, el proceso que realiza el trabajo abre una sesión nueva por WARP, comprueba el host, publica la revisión aprobada de Docs, verifica la V1 y la V2 y deja evidencias. La misma prueba desde una Terminal humana se registra por separado. Utilizar otro equipo para administrar el servidor no acredita este recorrido.

[Arquitectura V2](../arquitectura-v2.md) · [Pruebas de red](trl-vpn-diagnostico.md) · [Acceso SSH](trl-vpn-ssh.md) · [Servicio de documentación](../aplicaciones/replicant-lab.md)

## Usar Codex desde el Mac

1. Activa WARP e identifica la sesión con `ssh raul@nexus 'hostname -s && whoami'`. La salida esperada es `nexus` y `raul`, en ese orden.
2. En la app de Codex abre **Ajustes → Conexiones → SSH**, selecciona el alias `nexus` y comprueba que figura **Conectado**. Abre en esa conexión la carpeta de Nexus en la que quieres trabajar.
3. En una terminal del servidor comprueba `codex --version` y `codex login status`. El piloto usó Codex 0.177.1 con la sesión de ChatGPT de la cuenta de trabajo en Nexus. Completa cualquier autenticación nueva con el código que genere la propia CLI.
4. Si necesitas comprobar el sandbox Linux, ejecuta `codex sandbox -- /usr/bin/hostname -s` en Nexus. Debe devolver `nexus`. En el piloto Ubuntu 24.04 usó `/usr/bin/bwrap` y el perfil de AppArmor `bwrap-userns-restrict` suministrado por Ubuntu. Se verificó `kernel.apparmor_restrict_unprivileged_userns=1`. Usa `command -v bwrap` para detectar un binario que esté tomando precedencia en el PATH.

Para acceso a Docs desde fuera, confirma WARP y abre `http://192.168.18.220:8082/arquitectura-v2/`. Con el mismo dispositivo y una red exterior, reproduce el bloqueo de control mediante `nc -vz -G 5 192.168.18.220 8081`. Si cambia el puerto o se incorpora un dispositivo, repite ambas comprobaciones con su permiso específico. El [registro del piloto](../cambios/2026-12-11.md) distingue la publicación desde el puesto de administración y las pruebas desde el Mac.

## 1 · Preparar el cambio en GitHub

Partir de la última revisión de `ratienza/infra-replicant-lab` en `main`, trabajar en una rama de alcance único y conservar `docs/arquitectura.md`. El origen de los contenidos es MkDocs. Los ficheros de descarga se regeneran en el entorno de compilación con las versiones del README. El contenedor final sirve contenido estático.

```bash
git status --short --branch
git remote -v
git fetch origin main
git rev-list --left-right --count HEAD...origin/main
git diff --stat origin/main
git diff --exit-code origin/main -- docs/arquitectura.md
python scripts/erasmushomes_panel.py check
python scripts/docs_pipeline.py generate
python scripts/docs_pipeline.py check
git diff --check
git status --short
```

Inspeccionar el remoto en privado y ocultar cualquier credencial incrustada. En una rama nueva esperar cero diferencias antes de editar. Después de editar revisar que las adiciones y los derivados coinciden con el cambio. La huella global afecta también a las fichas individuales. Una V1 idéntica en Markdown puede quedar dentro de un dossier con una huella nueva.

Revisar el PR, la vista móvil, la navegación de ambas versiones, los diagramas y las descargas. Esperar **Docs check** correcto, revisión y posterior integración autorizada. Obtener el SHA completo de la revisión integrada y comprobar el resultado de CI en esa revisión. Una rama de preparación no debe desplegarse como si fuese el `main` aprobado.

## 2 · Identificar el proceso que alcanza Nexus

Ejecutar en el entorno que realizará el despliegue. Antes de usar este bloque, completar la [verificación de identidad](trl-vpn-ssh.md) y comprobar que el alias resuelve al destino previsto.

```bash
date '+%Y-%m-%d %H:%M:%S %z'
warp-cli status
ssh -G raul@nexus | grep -E '^(user|hostname|port|identityfile) '
ssh -o BatchMode=yes -o ControlPath=none raul@nexus 'hostname -s && whoami'
```

Para una Terminal interactiva puede omitirse `BatchMode=yes` y utilizar la frase de paso de forma local. Contrastar la hora con el evento TCP de Gateway y la interfaz del destino. Si el entorno está aislado, registrar el rechazo exacto y detener ahí el despliegue. Trabajar con GitHub mediante su conector no prueba el acceso SSH.

## 3 · Preflight de solo lectura en Nexus

En la sesión SSH verificada, comprobar por separado cada salida. La cuenta debe ser la autorizada y el directorio, el checkout de infraestructura de Nexus.

```bash
hostname -s
whoami
cd /opt/apps/infra-replicant-lab || exit 1
git remote get-url origin
git status --porcelain
git branch --show-current
git rev-parse HEAD
docker compose config --services
docker compose ps docs
docker inspect --format '{{.Image}}' infra-replicant-docs
df -h .
```

Detenerse ante árbol sucio, otra rama, remoto inesperado, imagen desconocida, servicio distinto o espacio insuficiente. No descartar cambios ni imprimir la configuración completa de contenedores. El puerto de origen del proyecto está ligado a la dirección LAN del host. Ejecutar su comprobación local en Nexus, sin ampliar la excepción de Gateway.

```bash
ORIGEN=http://192.168.18.220:8082
curl -fsS -o /dev/null -w '%{http_code}\n' "$ORIGEN/arquitectura/"
```

Registrar SHA previo, identificador de imagen en ejecución, respuesta de la V1 y acceso alternativo disponible. Si el servicio previo no responde, investigar antes de sustituirlo.

## 4 · Actualizar únicamente Docs tras la aceptación

Ejecutar en una misma sesión Bash de Nexus, desde el directorio anterior y solo con autorización de publicación. Verificar previamente los pasos 1 a 3. Introducir el SHA de 40 caracteres aprobado de `main`. Si la rama se ha adelantado, revisar el cambio nuevo antes de continuar.

```bash
read -r -p 'SHA aprobado de main > ' APROBADO
test "${#APROBADO}" -eq 40 || exit 1
test "$(git branch --show-current)" = main || exit 1
ESTADO=$(git status --porcelain) || exit 1
test -z "$ESTADO" || exit 1
git fetch origin main || exit 1
test "$(git rev-parse origin/main)" = "$APROBADO" || exit 1
ANTERIOR=$(git rev-parse HEAD) || exit 1
git merge-base --is-ancestor "$ANTERIOR" "$APROBADO" || exit 1
git diff --exit-code "$ANTERIOR" "$APROBADO" -- docs/arquitectura.md compose.yml Dockerfile || exit 1
IMAGEN=$(docker inspect --format '{{.Image}}' infra-replicant-docs) || exit 1
RESPALDO="infra-replicant-docs:previa-$(date -u +%Y%m%d%H%M%S)"
docker image tag "$IMAGEN" "$RESPALDO" || exit 1
printf '%s\n' "$ANTERIOR" "$IMAGEN" "$RESPALDO"
git merge --ff-only "$APROBADO" || exit 1
test "$(git rev-parse HEAD)" = "$APROBADO" || exit 1
docker compose build docs || exit 1
docker compose up -d --no-deps --no-build docs || exit 1
```

Guardar el nombre completo del respaldo antes de tocar el servicio. Si falla la compilación, verificar el contenedor existente antes de actuar. El checkout podría estar actualizado mientras continúa sirviéndose la imagen anterior. No reiniciar el conector, las bases de datos ni los demás servicios.

## 5 · Verificar la revisión servida

Desde Nexus, repetir la consulta de imagen y comprobar contenidos. Estas rutas corresponden a la navegación de la V2. Si el servidor devuelve un error durante el arranque, comprobar el estado de Compose antes de reintentar.

```bash
docker compose ps docs
git rev-parse HEAD
docker inspect --format '{{.Image}}' infra-replicant-docs
docker image inspect --format '{{.Id}}' infra-replicant-docs:local
ORIGEN=http://192.168.18.220:8082
(
    set -eu
    shopt -s failglob
    TEMPORAL=$(mktemp -d)
    trap 'rm -f "$TEMPORAL/pagina" "$TEMPORAL/descarga" && rmdir "$TEMPORAL"' EXIT
    for ruta in arquitectura arquitectura-v2 red/trl-vpn operacion/trl-vpn-ssh operacion/trl-vpn-diagnostico operacion/trl-vpn-nexus cambios/2026-12-11; do
        curl -fsS "$ORIGEN/$ruta/" -o "$TEMPORAL/pagina"
        if [ "$ruta" = arquitectura ]; then
            grep -q 'Modelo general' "$TEMPORAL/pagina"
        else
            grep -q 'TRL-VPN' "$TEMPORAL/pagina"
        fi
        printf 'Verificado %s\n' "$ruta"
    done
    for archivo in docs/downloads/Replicant-Lab.{html,pdf} docs/downloads/apps/*.{html,pdf}; do
        curl -fsS "$ORIGEN/${archivo#docs/}" -o "$TEMPORAL/descarga"
        cmp "$archivo" "$TEMPORAL/descarga"
    done
)
```

Contrastar ambas imágenes y el SHA con los registrados. Abrir [Docs por HTTPS](https://docs.thereplicantlab.com/) desde el navegador autorizado, acceder por el índice y revisar V1, V2, diagramas y búsquedas. Descargar una pareja HTML/PDF, comprobar la V2 sin conexión y revisar el salto entre versiones. Una redirección al proveedor de identidad solo comprueba la barrera de entrada. Verificar además el contenido tras autenticarse.

Repetir el control negativo y comprobar que las demás publicaciones web siguen respondiendo conforme a sus políticas. Registrar la hora, la red de origen, el estado de la sesión, la política aplicada, el SHA, la imagen y el resultado sin volcar datos personales. Cerrar SSH y restablecer el estado de WARP acordado con el operador.

## 6 · Reversión del sitio

Si hay una regresión, confirmar primero que la etiqueta de respaldo apunta al ID previo anotado y que el proyecto Compose conserva la misma configuración. En la misma sesión, o reponiendo las variables desde el registro verificado, recuperar la imagen anterior exclusivamente para Docs.

```bash
test -n "$RESPALDO" && test -n "$IMAGEN" || exit 1
test "$(docker image inspect --format '{{.Id}}' "$RESPALDO")" = "$IMAGEN" || exit 1
docker image tag "$RESPALDO" infra-replicant-docs:local || exit 1
docker compose up -d --no-deps --no-build --force-recreate docs
docker inspect --format '{{.Image}}' infra-replicant-docs
```

Repetir la verificación previa de V1 y del nombre HTTPS. Anotar la divergencia entre checkout e imagen. Corregir o revertir la revisión mediante Git y PR, regenerar descargas y desplegar de nuevo tras revisión. No sobrescribir el árbol de trabajo. No retirar la VPN para corregir un fallo del contenido.

## Hoja de aceptación

| Evidencia | Criterio |
| --- | --- |
| Trayecto | Mac en red externa, WARP y evento de Gateway identificados para el ejecutor real |
| Sesión | Host y cuenta correctos con identidad verificada y sesión nueva |
| Entrega | SHA integrado, CI correcto, revisión de V1 sin diferencias |
| Ejecución | Imagen prevista en el contenedor de Docs y salida de Compose correcta |
| Lectura | V1 y V2 accesibles, descargas idénticas y navegador autenticado |
| Aislamiento | Control negativo vigente, otras aplicaciones sin regresiones |
| Recuperación | Etiqueta e ID previos anotados, consola de rescate disponible y resultado de cierre registrado |

[Estado del ensayo](../cambios/2026-12-11.md) · [Generación de portables](../autodocumentacion.md) · [Docker Compose up](https://docs.docker.com/reference/cli/docker/compose/up/)
