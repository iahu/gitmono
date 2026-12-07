#!/usr/bin/env bash
set -euo pipefail

BIN_DIR="${MGIT_BIN_DIR:-$HOME/.local/bin}"
ZSH_CUSTOM_DIR="${ZSH_CUSTOM:-${ZSH:-$HOME/.oh-my-zsh}/custom}"
PLUGIN_DIR="$ZSH_CUSTOM_DIR/plugins/mgit"

if [ -L "$BIN_DIR/mgit" ] || [ -f "$BIN_DIR/mgit" ]; then
  rm -f "$BIN_DIR/mgit"
  echo "Removed $BIN_DIR/mgit"
fi

if [ -L "$PLUGIN_DIR" ] || [ -d "$PLUGIN_DIR" ]; then
  rm -rf "$PLUGIN_DIR"
  echo "Removed $PLUGIN_DIR"
fi

echo "Done. If you added 'mgit' to ~/.zshrc plugins=(...), you can remove it now."
