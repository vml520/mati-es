#!/bin/bash
# ─────────────────────────────────────────────────────────────────────────────
#  Instalar Mati en español
#
#  Double-click this file to install the Spanish Mati, or run it in Terminal.
#  Running it again later updates it without touching the person's memories.
#
#  What it does, in order:
#    1. checks that this Mac can run Mati
#    2. installs Apple's Command Line Tools if they are missing (they include
#       Python, which Mati is written in)
#    3. installs the few Python packages Mati uses
#    4. installs Ollama, the free program that runs the language model
#    5. downloads the language model (about 2 GB)
#    6. puts Mati in a folder called "Mati-es" in the home folder
#    7. runs Mati's first-time setup, which asks a few questions
#    8. adds a "Mati en español" app to the Applications folder in the home
#       folder
#
#  It never asks for an administrator password and never uses `sudo`. Nothing
#  about the person is sent anywhere: the downloads are Apple's tools, Python
#  packages, Ollama, the model, and Mati itself.
#
#  ⚠️ THE ORIGINAL MATI MAY BE ON THIS MAC, AND IT IS NOT OURS TO TOUCH. It
#  lives in ~/Mati, its app is "Mati", and it listens on port 8756. This
#  version has its own folder, app name, port (8757) and keychain label, so
#  neither can stop, replace or read the other. Ollama and the model are the
#  only things the two share.
# ─────────────────────────────────────────────────────────────────────────────

set -u

MATI_ZIP="${MATI_ZIP_URL:-https://github.com/vml520/mati-es/archive/refs/heads/main.zip}"
OLLAMA_ZIP="https://ollama.com/download/Ollama-darwin.zip"
OLLAMA_API="http://127.0.0.1:11434"
PY=/usr/bin/python3
PACKAGES="numpy tiktoken pyobjc-core pyobjc-framework-Cocoa pyobjc-framework-NaturalLanguage"

# Where things go. These can be changed for testing; the defaults are what
# the README describes.
DEST="${MATI_DEST:-$HOME/Mati-es}"
APPS="${MATI_APPS:-$HOME/Applications}"
APP_NAME="Mati en español"

# ⚠️ THESE WOULD POINT SETUP AT ANOTHER MATI. Someone who runs the original
# with MATI_HOME set in their shell would have this version's setup open the
# original's memories.
unset MATI_HOME MATI_PORT MATI_APP_DIR

HERE="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" 2>/dev/null && pwd)"
TMP="$(mktemp -d -t mati-install)"
trap 'rm -rf "$TMP"' EXIT

bold=$'\033[1m'; dim=$'\033[2m'; off=$'\033[0m'
STEP=0
step()  { STEP=$((STEP + 1)); printf '\n%s%s. %s%s\n' "$bold" "$STEP" "$1" "$off"; }
say()   { printf '   %s\n' "$@"; }
ok()    { printf '   ✓ %s\n' "$1"; }
pause() { if [ -t 0 ]; then printf '\n%s' "${1:-Presiona Retorno para cerrar esta ventana.}"; read -r _; fi; }
fail()  {
    printf '\n   %sNo se pudo instalar Mati.%s\n' "$bold" "$off"
    for line in "$@"; do printf '   %s\n' "$line"; done
    printf '\n   Tus recuerdos no se tocaron. Cuando se arregle el problema, abre otra\n'
    printf '   vez este instalador: sigue desde donde se quedó.\n'
    pause
    exit 1
}

# Is the Mati in this folder the Spanish one? Its Spanish text is what tells
# it apart from the original.
is_spanish() { [ -f "$1/Mati/text/es.py" ]; }

ollama_up() { curl -s -m 3 -o /dev/null -w '%{http_code}' "$OLLAMA_API/api/version" 2>/dev/null | grep -q 200; }

clear 2>/dev/null
printf '%sInstalador de Mati en español%s\n' "$bold" "$off"
say "Aquí se instala Mati en esta Mac. Tarda de 10 a 30 minutos, casi todo en" \
    "descargas. Puedes dejarlo trabajando; te avisa cuando te necesite."

# Checked before anything is downloaded: a folder holding the original Mati is
# never installed over, however this was pointed at it.
if [ -d "$DEST/Mati" ] && ! is_spanish "$DEST"; then
    fail "En ${DEST} ya hay otro Mati, y no es la versión en español." \
         "No se cambió nada ahí."
fi
if [ -d "$HOME/Mati/Mati" ] && ! is_spanish "$HOME/Mati"; then
    say "" "Ya tienes el Mati original en esta Mac. Se queda como está: esta versión" \
        "va en su propia carpeta, con su propia app y sus propios recuerdos."
fi

# ── 1. the Mac ──────────────────────────────────────────────────────────────
step "Revisar esta Mac"
[ "$(uname -s)" = "Darwin" ] || fail "Mati solo funciona en macOS."
ram_gb=$(( $(sysctl -n hw.memsize 2>/dev/null || echo 0) / 1073741824 ))
free_gb=$(df -g "$HOME" 2>/dev/null | awk 'NR==2 {print $4}')
say "macOS $(sw_vers -productVersion 2>/dev/null), $(uname -m), ${ram_gb} GB de memoria, ${free_gb:-?} GB libres"
if [ "${free_gb:-99}" -lt 5 ]; then
    fail "Mati necesita unos 5 GB libres en el disco para el modelo y sus herramientas." \
         "Esta Mac tiene ${free_gb} GB libres."
fi
MODEL="llama3.2:3b"
if [ "$ram_gb" -lt 8 ]; then
    MODEL="llama3.2:1b"
    say "⚠️  Hay menos de 8 GB de memoria: Mati va a usar el modelo más chico, 1B,"
    say "    y aun así va a tardar en contestar. Lo mínimo de verdad son 8 GB."
fi
ok "Mati puede funcionar en esta Mac"

# ── 2. Python ───────────────────────────────────────────────────────────────
step "Python (las Command Line Tools de Apple)"
if ! xcode-select -p >/dev/null 2>&1; then
    say "Mati necesita las Command Line Tools, gratuitas, de Apple; incluyen Python."
    say "Se va a abrir una ventana: haz clic en ${bold}Instalar${off} y luego en ${bold}Aceptar${off}."
    say "Tarda de 5 a 20 minutos. Este instalador espera y sigue por su cuenta."
    xcode-select --install >/dev/null 2>&1
    waited=0
    until xcode-select -p >/dev/null 2>&1; do
        sleep 10; waited=$((waited + 10))
        if [ "$waited" -ge 3600 ]; then
            fail "Pasó una hora y las Command Line Tools no terminaron de instalarse." \
                 "Instálalas desde la ventana que apareció (o escribe" \
                 "  xcode-select --install" \
                 "en Terminal) y abre otra vez este instalador."
        fi
    done
fi
"$PY" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)' 2>/dev/null \
    || fail "Se necesita Python 3.9 o más nuevo, y ${PY} no lo es."
ok "Python $("$PY" -c 'import platform; print(platform.python_version())')"

# ── 3. Python packages ──────────────────────────────────────────────────────
step "Los paquetes de Python que usa Mati"
if "$PY" -c 'import numpy, tiktoken, objc, Foundation, NaturalLanguage' 2>/dev/null; then
    ok "ya están instalados"
else
    say "Instalando: ${PACKAGES}"
    "$PY" -m pip install --user --disable-pip-version-check --no-warn-script-location -q $PACKAGES \
        || fail "No se pudieron instalar los paquetes de Python. Revisa la conexión a" \
                "internet y abre otra vez este instalador."
    "$PY" -c 'import numpy, tiktoken, objc, Foundation, NaturalLanguage' 2>/dev/null \
        || fail "Los paquetes de Python se instalaron, pero no cargan."
    ok "instalados"
fi

# ── 4. Ollama ───────────────────────────────────────────────────────────────
step "Ollama, que hace funcionar el modelo de lenguaje"
find_ollama() {
    for d in /Applications "$HOME/Applications"; do
        [ -d "$d/Ollama.app" ] && { echo "$d/Ollama.app"; return 0; }
    done
    return 1
}
if ollama_up; then
    ok "Ollama está funcionando"
else
    app="$(find_ollama)"
    if [ -z "$app" ] && command -v ollama >/dev/null 2>&1; then
        say "Abriendo Ollama…"
        nohup ollama serve >/dev/null 2>&1 </dev/null &
    else
        if [ -z "$app" ]; then
            say "Descargando Ollama (unos 230 MB)…"
            curl -fL --progress-bar -o "$TMP/Ollama.zip" "$OLLAMA_ZIP" \
                || fail "No se pudo descargar Ollama. Revisa la conexión a internet."
            ditto -x -k "$TMP/Ollama.zip" "$TMP/ollama" \
                || fail "No se pudo abrir la descarga de Ollama."
            target=/Applications
            [ -w "$target" ] || { target="$HOME/Applications"; mkdir -p "$target"; }
            mv "$TMP/ollama/Ollama.app" "$target/" \
                || fail "No se pudo mover Ollama a ${target}."
            app="$target/Ollama.app"
            ok "Ollama quedó en ${target}"
        fi
        say "Abriendo Ollama. Si muestra su ventana de bienvenida, puedes cerrarla."
        open "$app"
    fi
    waited=0
    until ollama_up; do
        sleep 3; waited=$((waited + 3))
        [ "$waited" -ge 120 ] && fail "Ollama no arrancó. Ábrelo desde Aplicaciones" \
                                      "y luego abre otra vez este instalador."
    done
    ok "Ollama está funcionando"
fi

# ── 5. the language model ───────────────────────────────────────────────────
step "El modelo de lenguaje (${MODEL})"
if curl -s -m 10 "$OLLAMA_API/api/tags" | grep -q "\"$MODEL\""; then
    ok "ya está descargado"
else
    say "Descargando. Es lo más pesado: unos 2 GB para el modelo 3B."
    MODEL="$MODEL" OLLAMA_API="$OLLAMA_API" "$PY" - <<'PULL' || fail "No se pudo descargar el modelo. Revisa la conexión a internet."
import json, os, sys, urllib.request
model, api = os.environ["MODEL"], os.environ["OLLAMA_API"]
req = urllib.request.Request(
    api + "/api/pull",
    data=json.dumps({"model": model, "name": model, "stream": True}).encode(),
    headers={"Content-Type": "application/json"})
last = ""
with urllib.request.urlopen(req, timeout=7200) as r:
    for raw in r:
        d = json.loads(raw or b"{}")
        if d.get("error"):
            print("\n   " + d["error"]); sys.exit(1)
        status, total, done = d.get("status", ""), d.get("total"), d.get("completed")
        if total and done:
            sys.stdout.write("\r   %-28s %5.1f%% de %.1f GB" % (
                status[:28], 100.0 * done / total, total / 1e9))
        elif status != last:
            sys.stdout.write("\n   " + status)
        last = status
        sys.stdout.flush()
print()
PULL
    ok "descargado"
fi

# ── 6. Mati ─────────────────────────────────────────────────────────────────
step "Mati"
FIRST=1
[ -d "$DEST/Mati" ] && FIRST=0
if [ -f "$HERE/Mati/server.py" ]; then
    SRC="$HERE"                        # opened from inside a downloaded folder
else
    say "Descargando Mati…"
    curl -fsSL -o "$TMP/mati.zip" "$MATI_ZIP" || fail "No se pudo descargar Mati."
    ditto -x -k "$TMP/mati.zip" "$TMP/src" || fail "No se pudo abrir la descarga de Mati."
    SRC="$(ls -d "$TMP"/src/*/ 2>/dev/null | head -1)"
    SRC="${SRC%/}"
    [ -f "$SRC/Mati/server.py" ] || fail "Mati no venía en la descarga."
fi
is_spanish "$SRC" || fail "Lo que se descargó no es la versión en español de Mati."
if [ "$(cd "$SRC" && pwd)" = "$(mkdir -p "$DEST" && cd "$DEST" && pwd)" ]; then
    ok "este instalador ya está en ${DEST}; no hay nada que copiar"
elif [ -d "$DEST/.git" ]; then
    say "${DEST} es una copia de git, así que se queda como está. Actualízala con git pull."
else
    # ⚠️ YOUR MEMORIES LIVE IN $DEST/.cache AND ARE NEVER OVERWRITTEN. An update
    # replaces Mati's code; from .cache it only adds files that are missing.
    # Stop the Mati that is running from THIS folder, so it can be updated —
    # and only that one: whatever else is listening on the port is not ours.
    if [ "$FIRST" = 0 ] && [ -x "$DEST/installer/start-mati.sh" ] \
            && [ "$("$DEST/installer/start-mati.sh" --status)" = "running" ]; then
        say "Mati está funcionando. Se va a detener para actualizarlo…"
        "$DEST/installer/start-mati.sh" --stop
    fi
    SRC="$SRC" DEST="$DEST" "$PY" - <<'COPY' || fail "No se pudieron copiar los archivos de Mati a ${DEST}."
import os, shutil
src, dest = os.environ["SRC"], os.environ["DEST"]
skip = {".git", ".cache", "__pycache__", ".DS_Store"}
for name in os.listdir(src):
    if name in skip:
        continue
    a, b = os.path.join(src, name), os.path.join(dest, name)
    if os.path.isdir(a):
        shutil.copytree(a, b, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns("__pycache__", ".DS_Store"))
    else:
        shutil.copy2(a, b)
cache_src, cache_dest = os.path.join(src, ".cache"), os.path.join(dest, ".cache")
os.makedirs(cache_dest, exist_ok=True)
if os.path.isdir(cache_src):
    for name in os.listdir(cache_src):
        b = os.path.join(cache_dest, name)
        if not os.path.exists(b):
            shutil.copy2(os.path.join(cache_src, name), b)
COPY
    chmod +x "$DEST/Instalar Mati.command" "$DEST/installer/start-mati.sh" 2>/dev/null
    if [ "$FIRST" = 1 ]; then ok "instalado en ${DEST}"; else ok "actualizado en ${DEST}; tus recuerdos no se tocaron"; fi
fi

if [ "$MODEL" != "llama3.2:3b" ]; then
    (cd "$DEST" && "$PY" -c "from Mati import config as C; C.save_settings(local_model='$MODEL')") \
        || say "⚠️  No se pudo guardar el modelo más chico; tal vez Mati pida llama3.2:3b."
fi

# ── 7. first-time setup ─────────────────────────────────────────────────────
step "Configuración inicial"
if [ "$FIRST" = 0 ]; then
    ok "ya estaba hecha (para repetirla: cd \"${DEST}\" && ${PY} -m Mati.setup)"
elif [ -n "${MATI_SKIP_SETUP:-}" ]; then
    ok "se omitió"
else
    say "Mati va a revisar esta Mac y a hacerte unas preguntas:"
    say "  • si quieres poner tus recuerdos bajo llave (con Touch ID, si esta Mac lo tiene)"
    say "  • cómo llamarte y un poco sobre ti; todo es opcional, menos el nombre"
    say ""
    say "${bold}Si los pones bajo llave, te muestra una FRASE DE RECUPERACIÓN.${off}"
    say "${bold}Anótala y guárdala en un lugar seguro.${off} Es la única forma de volver a"
    say "tus recuerdos si algún día se pierde el llavero de esta Mac."
    pause "Presiona Retorno para empezar. "
    (cd "$DEST" && "$PY" -m Mati.setup) \
        || say "⚠️  La configuración no terminó. Puedes hacerla cuando quieras:" "    cd \"${DEST}\" && ${PY} -m Mati.setup"
fi

# ── 8. the Mati app ─────────────────────────────────────────────────────────
step "La app de Mati"
mkdir -p "$APPS"
START="$DEST/installer/start-mati.sh"
q_start="${START//\\/\\\\}"; q_start="${q_start//\"/\\\"}"
cat > "$TMP/Mati.applescript" <<APPLESCRIPT
on run
	set s to quoted form of "$q_start"
	set matiStatus to do shell script s & " --status"
	if matiStatus is "busy" then
		display dialog "Otro programa está usando el puerto de Mati, así que Mati no puede abrir. Cierra ese programa y abre Mati otra vez." buttons {"Aceptar"} default button "Aceptar" with icon caution with title "$APP_NAME"
		return
	end if
	if matiStatus is "running" then
		set r to display dialog "Mati está funcionando." buttons {"Detener Mati", "Abrir Mati"} default button "Abrir Mati" with title "$APP_NAME"
		if button returned of r is "Detener Mati" then
			display notification "Deteniendo Mati. Primero guarda todo; puede tardar un par de minutos." with title "$APP_NAME"
			do shell script s & " --stop"
			display notification "Mati se detuvo." with title "$APP_NAME"
		else
			do shell script s & " --open"
		end if
		return
	end if
	display notification "Abriendo Mati. La ventana aparece cuando esté listo." with title "$APP_NAME"
	try
		do shell script s & " --start"
	on error e
		display dialog "Mati no pudo abrir." & return & return & e buttons {"Aceptar"} default button "Aceptar" with icon caution with title "$APP_NAME"
	end try
end run
APPLESCRIPT
rm -rf "$APPS/$APP_NAME.app"
osacompile -o "$APPS/$APP_NAME.app" "$TMP/Mati.applescript" >/dev/null \
    || fail "No se pudo crear la app de Mati en ${APPS}."
icon="$DEST/app/icons/icon-1024.png"
if [ -f "$icon" ]; then
    set_icon() {
        local set="$TMP/Mati.iconset"; mkdir -p "$set"
        for s in 16 32 128 256 512; do
            sips -z $s $s "$icon" --out "$set/icon_${s}x${s}.png" >/dev/null 2>&1 || return 1
            sips -z $((s * 2)) $((s * 2)) "$icon" --out "$set/icon_${s}x${s}@2x.png" >/dev/null 2>&1 || return 1
        done
        iconutil -c icns "$set" -o "$APPS/$APP_NAME.app/Contents/Resources/applet.icns" 2>/dev/null
    }
    set_icon || true
    touch "$APPS/$APP_NAME.app"
fi
ok "${APP_NAME} está en ${APPS}; arrástrala al Dock para tenerla a la mano"

printf '\n%sMati ya está instalado.%s\n' "$bold" "$off"
say "Abre ${bold}${APP_NAME}${off} desde la carpeta Aplicaciones de tu carpeta de inicio."
say "La primera vez tarda uno o dos minutos; después, la ventana de Mati se abre en"
say "tu navegador. Ya puedes borrar la carpeta que descargaste: Mati vive en"
say "${DEST}."
if [ -z "${MATI_NO_OPEN:-}" ]; then
    open "$APPS/$APP_NAME.app"
fi
pause
