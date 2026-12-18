# Agentic Coding – Samstag-Paket

Hier findet ihr die Übungsprojekte für den Samstag (`corona-tool/` und `login-app/`).
Ladet das Repository über **Code → Download ZIP** herunter und entpackt es in einen Ordner eurer Wahl.

---

## Einrichtung (Windows, macOS, Linux)

### 1. Code-Editor (empfohlen)
Installiert einen Editor, mit dem ihr Code bequem lesen und Änderungen prüfen könnt, z. B. **[VS Code](https://code.visualstudio.com/)**.

---

### 2. `uv` & Python
Wir verwenden **[`uv`](https://docs.astral.sh/uv/)** zum Starten der Projekte. `uv` installiert automatisch eine passende Python-Version (≥ 3.12 inkl. `tkinter`) sowie alle benötigten Pakete.

- **Windows (PowerShell):**
  ```powershell
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```
- **macOS & Linux (Terminal):**
  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```

Danach das Terminal **neu öffnen** und prüfen:
```bash
uv --version
```

*(Optional: Falls ihr Python separat installieren möchtet, nutzt Python ≥ 3.12 von [python.org](https://www.python.org/downloads/). Unter Debian/Ubuntu braucht System-Python für grafische Oberflächen zusätzlich `sudo apt install python3-tk` – mit `uv run` wird `tkinter` automatisch mitgeliefert.)*

---

### 3. OpenCode (Coding-Agent)

- **macOS & Linux (Terminal):**
  ```bash
  curl -fsSL https://opencode.ai/v2/install | bash
  ```
  *(Alternativ mit Homebrew: `brew install anomalyco/tap/opencode-v2`)*
- **Windows:**
  - **Ohne Node.js:** Standalone-Binary für Windows (`x64` / `ARM64`) von [opencode.ai](https://opencode.ai) herunterladen und in einen Ordner im `PATH` legen.
  - **Mit Node.js (`npm`):**
    ```powershell
    npm install -g @opencode/cli@latest
    ```
  - *(Alternativ in WSL das Linux-Installationsskript verwenden.)*

Danach das Terminal **neu öffnen** und prüfen:
```bash
opencode --version
```

---

### 4. `opencode.json` ablegen
Die Datei **`opencode.json`** bekommt ihr zu Kursbeginn von uns.

**Option A – Global (empfohlen, gilt einmalig für alle Projekte):**
- **macOS / Linux:** `~/.config/opencode/opencode.json`
  ```bash
  mkdir -p ~/.config/opencode
  cp /pfad/zur/opencode.json ~/.config/opencode/opencode.json
  ```
- **Windows (PowerShell):** `C:\Users\<DeinBenutzername>\.config\opencode\opencode.json`
  ```powershell
  New-Item -ItemType Directory -Force "$env:USERPROFILE\.config\opencode"
  Copy-Item "C:\pfad\zur\opencode.json" "$env:USERPROFILE\.config\opencode\opencode.json"
  ```

**Option B – Pro Projekt:**
Legt `opencode.json` direkt in den Projektordner, in dem ihr `opencode` startet (z. B. `corona-tool/opencode.json`).

> **Wichtig:** `opencode.json` enthält den Kurs-API-Key. Bitte **nicht** auf GitHub hochladen oder weitergeben.

---

## Schnelltest vor dem Start

Wechselt im Terminal in einen entpackten Projektordner und prüft beides:

```bash
cd corona-tool
uv run main.py
```

*(Beim ersten Start lädt `uv` kurz Python und `matplotlib` herunter. Mit `q` wieder beenden.)*

Anschließend OpenCode starten:
```bash
opencode
```

Wenn OpenCode ohne Fehlermeldung startet, seid ihr bereit!
