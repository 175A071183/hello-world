#!/usr/bin/env bash
# Install Blender as a Python module (bpy) into a venv. Usage: setup.sh [venv_dir]
set -euo pipefail
VENV="${1:-$HOME/.blender-venv}"
PY=$(command -v python3.13 || command -v python3)
[ -x "$VENV/bin/python" ] || "$PY" -m venv "$VENV"
"$VENV/bin/python" -c "import bpy" 2>/dev/null || "$VENV/bin/pip" install -q bpy
"$VENV/bin/python" -c "import bpy; print('bpy', bpy.app.version_string, 'ready at', '$VENV/bin/python')"
