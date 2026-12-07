# mgit Oh My Zsh plugin
# Adds shell wrapper for `mgit cd <repo>` and completion fpath.

fpath=("${0:A:h}" $fpath)

mgit() {
  if [[ "$1" == "cd" ]]; then
    if [[ "$2" == "-" ]]; then
      builtin cd -
      return $?
    fi
    local target
    if [[ $# -eq 1 ]]; then
      target="$(command mgit cd)" || return $?
    else
      target="$(command mgit path "$2")" || return $?
    fi
    builtin cd -- "$target"
    return $?
  fi
  command mgit "$@"
}
