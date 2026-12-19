# Agentic Coding – Samstag-Paket

Hier findet ihr die Übungsprojekte für den Samstag (`corona-tool/` und `login-app/`).
Ladet das Repository über **Code → Download ZIP** herunter und entpackt es in einen Ordner eurer Wahl.

---

## Einrichtung (Windows, macOS, Linux)

### 1. Programme installieren
Ladet die drei Programme herunter und installiert sie:

1. **VS Code** (Editor): [code.visualstudio.com/download](https://code.visualstudio.com/download)
2. **uv** (startet die Python-Projekte, installiert Python automatisch mit): [docs.astral.sh/uv/getting-started/installation](https://docs.astral.sh/uv/getting-started/installation/)
3. **OpenCode** (Coding-Agent): [opencode.ai/download](https://opencode.ai/download)

Danach VS Code und OpenCode öffnen.

---

### 2. `opencode.json` ablegen
Die Datei **`opencode.json`** bekommt ihr zu Kursbeginn von uns. Speichert sie in euren **Downloads**-Ordner und kopiert sie dann mit **einem** Befehl an die richtige Stelle:

- **macOS / Linux (Terminal):**
  ```bash
  mkdir -p ~/.config/opencode && cp ~/Downloads/opencode.json ~/.config/opencode/
  ```
- **Windows (PowerShell):**
  ```powershell
  mkdir -Force ~\.config\opencode; cp ~\Downloads\opencode.json ~\.config\opencode\
  ```

> **Wichtig:** `opencode.json` enthält den Kurs-API-Key. Bitte **nicht** auf GitHub hochladen oder weitergeben.

---

## Schnelltest vor dem Start

Wechselt im Terminal in einen entpackten Projektordner und prüft beides:

```bash
cd corona-tool
uv run main.py
```


Wenn OpenCode ohne Fehlermeldung startet, seid ihr bereit!
