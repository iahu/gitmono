#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BIN_DIR="${GITS_BIN_DIR:-$HOME/.local/bin}"
ZSH_CUSTOM_DIR="${ZSH_CUSTOM:-${ZSH:-$HOME/.oh-my-zsh}/custom}"
PLUGIN_DIR="$ZSH_CUSTOM_DIR/plugins/gits"

mkdir -p "$BIN_DIR"
ln -sfn "$REPO_DIR/bin/gits" "$BIN_DIR/gits"
echo "Linked CLI: $BIN_DIR/gits -> $REPO_DIR/bin/gits"

if [ -d "${ZSH:-$HOME/.oh-my-zsh}" ]; then
  mkdir -p "$ZSH_CUSTOM_DIR/plugins"
  if [ -d "$PLUGIN_DIR" ] && [ ! -L "$PLUGIN_DIR" ]; then
    rm -rf "$PLUGIN_DIR"
  fi
  ln -sfn "$REPO_DIR/zsh" "$PLUGIN_DIR"
  echo "Linked Oh My Zsh plugin: $PLUGIN_DIR -> $REPO_DIR/zsh"
  echo ""
  echo "Next steps:"
  echo "  1. Ensure 'gits' is in your ~/.zshrc plugins=(... gits)"
  echo "  2. Run 'gits init' in your workspace root (e.g. ~/Developer)"
  echo "  3. Restart shell: exec zsh"
else
  echo ""
  echo "Oh My Zsh not detected. Add the following to your ~/.zshrc:"
  echo "  fpath=(\"$REPO_DIR/zsh\" \$fpath)"
  echo "  source \"$REPO_DIR/zsh/gits.plugin.zsh\""
  echo "  autoload -Uz compinit && compinit"
fi

case ":$PATH:" in
  *":$BIN_DIR:"*) ;;
  *)
    echo ""
    echo "Note: $BIN_DIR is not in your PATH. Add:"
    echo "  export PATH=\"$BIN_DIR:\$PATH\""
    ;;
esac
