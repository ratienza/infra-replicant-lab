# TRL Nexus Notifications · v1.0

**Estado al 20/12/2026:** instalado, activo y habilitado en Nexus. Bot privado
vinculado al propietario. No es una aplicación comercial ni un endpoint HTTP.
No depende de que RAN-CASA o el Mac estén encendidos.

## Uso

| Comando | Resultado |
| --- | --- |
| /menu | Menú de comandos. |
| /status | Encargos activos y recientes, estado, nombre, fase, avance declarado, estimación de tiempo restante y hora prevista de cierre, y última actividad en Europe/Madrid. |

Los avisos automáticos señalan proceso finalizado con resultado disponible,
proceso parado sin resultado o bloqueo/fallo comunicado. El mensaje de fin
es **una llamada a revisión PM**, nunca aceptación, merge o despliegue. Si
un encargo no publica porcentaje, se muestra «No comunicado».
La ETA se extrapola linealmente desde el inicio hasta el último hito real:
es orientativa, no compromiso. Sin avance suficiente, hito reciente o
actualizado, no se inventa una previsión; si se supera, se pide nuevo hito.
Se verificó detección de un encargo real y comunicación de avance sin interrumpir su ejecución.

## Arquitectura

- Unidad systemd de usuario trl-notify.service habilitada, Linger=yes.
  Python estándar, sin servidor ni nuevo puerto, consulta saliente a Telegram
  con long polling (15 s).
- Ejecutable: ~/.local/bin/trl-notify; unidad: ~/.config/systemd/user/trl-notify.service.
- Configuración privada: ~/.config/trl-notify/telegram.json, modo 0600,
  token y chat autorizado **no versionados**. Solo se responde al chat vinculado.
- Estado persistente: ~/.local/state/trl-notify/state.json, modo 0600.
  Guarda offsets y avisos observados; deduplicación de transiciones (una
  interrupción de red excepcional puede repetir un envío).
- Monitoriza ~/.local/share/codex-jobs/<id> mediante ENCARGO.md, PID y directorio
  de proceso, fecha de actividad de codex.log, existencia de RESULTADO.md y
  progreso explícito. No lee ni transmite contenido de logs/resultados.
- Fuentes versionadas: scripts/trl-notify/ (ejecutable, unidad, asistente de
  vinculación y fragmento de instrucciones Codex). Los nombres amigables
  opcionales se guardan en ~/.config/trl-notify/job-labels.json, fuera de Git.

## Protocolo para Codex

Al iniciar cada encargo formal y en los hitos verificables:

~~~bash
~/.local/bin/trl-notify report ID-DEL-ENCARGO 40 "Pruebas de integración" --state working
~~~

Estados: working, blocked, failed, ready. El 40 es solo un ejemplo;
calcular porcentajes por hitos acreditados. No marcar ready o 100 % hasta
culminar requisitos y evidencias; el bot no declara listo un proceso activo.

Si el sandbox impide escribir fuera del repositorio, actualizar una única
línea del HANDOFF.md que ya mantiene Codex, con el ID exacto:

~~~text
TRL_PROGRESS: ID-DEL-ENCARGO | 40% | working | Pruebas de integración
~~~

Fase breve y sin secretos, importes, PII ni referencias financieras.
RESULTADO.md y HANDOFF.md conservan pruebas y referencias para revisión PM.

## Instalación o recuperación controlada

En Nexus como el usuario propietario, desde una copia verificada de este
repositorio. Verificar primero si el servicio existe; **no sobreescribir**
credenciales, unidad, ejecutable o AGENTS.md ajenos. El siguiente procedimiento
es para instalación nueva; si ya existe, comparar con cmp, respaldar los
archivos y el estado, y autorizar explícitamente el reemplazo.

~~~bash
cd /ruta/al/checkout/infra-replicant-lab
python3 scripts/trl-notify/trl-notify selftest
install -d -m 700 ~/.local/bin ~/.config/systemd/user
test ! -e ~/.local/bin/trl-notify
test ! -e ~/.config/systemd/user/trl-notify.service
install -m 700 scripts/trl-notify/trl-notify ~/.local/bin/trl-notify
install -m 600 scripts/trl-notify/trl-notify.service ~/.config/systemd/user/trl-notify.service
# Solo si no existe configuración privada:
python3 scripts/trl-notify/pair.py
loginctl show-user "$USER" -p Linger
systemctl --user daemon-reload
systemctl --user enable --now trl-notify.service
~/.local/bin/trl-notify selftest
~/.local/bin/trl-notify test
~~~

La vinculación pide token de BotFather sin eco y código aleatorio enviado
al chat privado. Si ya existe configuración válida, omitir asistente.
Solicitar autorización antes de activar linger si no está autorizado.
Integrar sin sobrescribir el fragmento codex-agents-snippet.md en AGENTS.md
global de Codex; reiniciar Codex para que futuros encargos lean la regla.

## Operación y diagnóstico

~~~bash
~/.local/bin/trl-notify status
~/.local/bin/trl-notify selftest
systemctl --user is-active trl-notify.service
systemctl --user is-enabled trl-notify.service
journalctl --user -u trl-notify.service -n 30 --no-pager
~/.local/bin/trl-notify test
~~~

Probar /menu y /status desde el chat vinculado. Ante fallo comprobar permisos
y conexión saliente sin imprimir token. No ejecutar dos pollers a la vez.
Desactivar reversiblemente solo este servicio con
systemctl --user disable --now trl-notify.service; reactivar con
systemctl --user enable --now trl-notify.service. Conservar estado privado
para evitar reenvíos; perderlo puede repetir avisos.

## Evidencia y límites

20/12/2026: selftest de estado, avance, ETA, resultado, deduplicación y
control de chat superado; servicio activo/habilitado; comandos registrados en
Telegram; envío de prueba aceptado por API y funcionamiento confirmado por
Raúl; detección de un encargo y siguiente avance real observados.
No se han detenido ni reconfigurado otros procesos. No se ha ensayado
reinicio completo de Nexus ni fallo real de red. La supervisión cubre
encargos que respetan la estructura indicada, no cualquier sesión interactiva
de Codex. Ningún aviso de ejecución acredita la aprobación del Product Owner.
