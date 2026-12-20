# Protocolo TRL — notificaciones Nexus

Aplicar únicamente a encargos formales de The Replicant Lab ejecutados desde
`~/.local/share/codex-jobs/<id>/repo`, no a conversaciones ordinarias.

- Al comenzar, en cada hito real (o cambio significativo de estado) y antes
  de cerrar, actualiza el avance verificable mediante:
  `~/.local/bin/trl-notify report <id> <0-100> "Fase real, sin datos privados"`.
  Opciones de estado: `--state working|blocked|failed|ready`.
- Si el sandbox impide acceder al comando o escribir fuera del repositorio,
  actualiza en el HANDOFF.md que ya debes mantener una sola línea de formato:
  `TRL_PROGRESS: <id> | 40% | working | Pruebas de integración`.
  Sustituye el porcentaje de ejemplo por el avance real del encargo.
- Nunca inventar porcentajes; calcularlos por hitos de aceptación acreditados.
  No transmitir importes, PII, tokens, datos de cuentas, logs ni secretos.
- No marcar ready ni 100% hasta completar las pruebas y evidencias exigidas.
  Si hay un bloqueo o una validación fallida, registra el motivo general y
  conserva el avance. El bot avisará de los cambios y del fin del proceso.
- Mantener ENCARGO.md, pid y RESULTADO.md en el directorio del encargo mediante
  el mecanismo de ejecución existente; nunca editar los de otro encargo.
  RESULTADO.md y HANDOFF.md deben distinguir listo para PM de aceptación final.
- No detener, reiniciar ni reconfigurar el bot ni leer su archivo de credenciales.
