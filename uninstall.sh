#!/usr/bin/env bash
set -euo pipefail

BIN_DIR="${GITMONO_BIN_DIR:-$HOME/.local/bin}"
ZSH_CUSTOM_DIR="${ZSH_CUSTOM:-${ZSH:-$HOME/.oh-my-zsh}/custom}"
PLUGIN_DIR="$ZSH_CUSTOM_DIR/plugins/gitmono"

for cmd in gitmono gitm; do
  if [ -L "$BIN_DIR/$cmd" ] || [ -f "$BIN_DIR/$cmd" ]; then
    rm -f "$BIN_DIR/$cmd"
    echo "Removed $BIN_DIR/$cmd"
  fi
done

if [ -L "$PLUGIN_DIR" ] || [ -d "$PLUGIN_DIR" ]; then
  rm -rf "$PLUGIN_DIR"
  echo "Removed $PLUGIN_DIR"
fi

echo "Done. If you added 'gitmono' to ~/.zshrc plugins=(...), you can remove it now."
