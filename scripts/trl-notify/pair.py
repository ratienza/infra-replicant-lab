#!/usr/bin/env python3
"""Pair private Telegram chat without exposing the token."""
import getpass, json, os, secrets, urllib.request
from pathlib import Path
os.umask(0o077)
config=Path.home()/".config/trl-notify/telegram.json"
if config.exists() or config.is_symlink():
    raise SystemExit("Ya existe configuración: no se sobreescribe.")
token=getpass.getpass("Token de BotFather: ").strip()
def api(method,data=None):
    req=urllib.request.Request(
        "https://api.telegram.org/bot"+token+"/"+method,
        data=json.dumps(data or {}).encode(),
        headers={"Content-Type":"application/json"})
    try:
        with urllib.request.urlopen(req,timeout=20) as res: obj=json.load(res)
        if not obj.get("ok"): raise RuntimeError()
        return obj["result"]
    except Exception:
        raise SystemExit("Error de Telegram (sin datos sensibles).") from None
api("getMe")
code=secrets.token_hex(4)
print(f"Envía {code} al bot en tu chat privado y pulsa Enter aquí.")
with open("/dev/tty",encoding="utf-8") as tty: tty.readline()
matches=[u["message"]["chat"]["id"] for u in api("getUpdates")
         if u.get("message",{}).get("text")==code
         and u["message"].get("chat",{}).get("type")=="private"]
if len(set(matches))!=1: raise SystemExit("Vinculación no identificada de forma unívoca.")
chat_id=matches[0]
api("sendMessage",{"chat_id":chat_id,"text":"TRL Nexus Notifications: conexión verificada."})
config.parent.mkdir(parents=True,exist_ok=True)
config.parent.chmod(0o700)
with config.open("x",encoding="utf-8") as f: json.dump({"token":token,"chat_id":chat_id},f)
print("Configuración guardada con permisos privados.")
