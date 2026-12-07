# gitmono Oh My Zsh plugin
# Adds shell wrapper for `gitmono cd <repo>` and completion fpath.

fpath=("${0:A:h}" $fpath)

gitmono() {
  if [[ "$1" == "cd" ]]; then
    if [[ "$2" == "-" ]]; then
      builtin cd -
      return $?
    fi
    local target
    if [[ $# -eq 1 ]]; then
      target="$(command gitmono cd)" || return $?
    else
      target="$(command gitmono path "$2")" || return $?
    fi
    builtin cd -- "$target"
    return $?
  fi
  if [[ "$1" == ("wt"|"worktree") && "$2" == "add" ]]; then
    local has_cd=0 arg
    for arg in "${@:3}"; do
      if [[ "$arg" == "--cd" || "$arg" == "-c" ]]; then
        has_cd=1
        break
      fi
    done
    if (( has_cd )); then
      local out target
      out="$(command gitmono "$@" --print-path)" || return $?
      target="${out##*$'\n'}"
      if [[ -d "$target" ]]; then
        builtin cd -- "$target"
        return $?
      fi
      print -r -- "$out"
      return 0
    fi
  fi
  command gitmono "$@"
}

gitm() {
  gitmono "$@"
}
