#!/usr/bin/env bash
set -euo pipefail

BIN_DIR="${GITS_BIN_DIR:-$HOME/.local/bin}"
ZSH_CUSTOM_DIR="${ZSH_CUSTOM:-${ZSH:-$HOME/.oh-my-zsh}/custom}"
PLUGIN_DIR="$ZSH_CUSTOM_DIR/plugins/gits"

if [ -L "$BIN_DIR/gits" ] || [ -f "$BIN_DIR/gits" ]; then
  rm -f "$BIN_DIR/gits"
  echo "Removed $BIN_DIR/gits"
fi

if [ -L "$PLUGIN_DIR" ] || [ -d "$PLUGIN_DIR" ]; then
  rm -rf "$PLUGIN_DIR"
  echo "Removed $PLUGIN_DIR"
fi

echo "Done. If you added 'gits' to ~/.zshrc plugins=(...), you can remove it now."
