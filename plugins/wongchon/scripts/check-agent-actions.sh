#!/bin/bash
# A PreToolUse hook that blocks an AI agent from merging or approving a pull
# request, pushing to main, or committing with a title that breaks the format.
# It warns about branch names.
#
# Reads the hook input from stdin. Exits with 2 to block. Any other failure
# also has to block, so set "onFailure": "block" on the hook.
# Needs jq or python3. Works with Bash 3.2, which macOS ships.
#
# A script that the agent writes and runs can still get around this. The
# ruleset on GitHub protects main from that, but nothing else stops a merge.

if ! type check_title > /dev/null 2>&1; then
  # shellcheck source=plugins/wongchon/scripts/commit-and-branch-rules.sh
  source "$(dirname "${BASH_SOURCE[0]}")/commit-and-branch-rules.sh" || exit 3
fi

# Splits a shell script into its simple commands, so that a rule can tell a
# command from text that only mentions it, such as a commit message.
#
# Prints each command as its words, with the quotes removed. Words end with
# \037 and commands with \036. A here-document is the last word and starts with
# \034. \035 stands for a value that is only known when the script runs.
#
# This covers what agents normally write. It is not a complete shell parser.
IFS= read -r -d '' SPLIT_COMMANDS <<'AWK'
{ S = S $0 "\n" }
END { EOW = "\037"; EOC = "\036"; UNKNOWN = "\035"; BODY = "\034"; D = 0; start(); lex("") }

function start() { D++; cmd[D] = word[D] = ""; has[D] = count[D] = skip[D] = waiting[D] = 0 }
function char() { return substr(S, P, 1) }
function add(text) { word[D] = word[D] text; has[D] = 1 }
function end_word() {
  if (has[D] && !skip[D]) cmd[D] = cmd[D] word[D] EOW
  if (has[D]) skip[D] = 0
  word[D] = ""; has[D] = 0
}
function end_command() {
  end_word()
  if (cmd[D] != "") { C[D, ++count[D]] = cmd[D]; H[D, count[D]] = "" }
  cmd[D] = ""; skip[D] = 0
}

# Reads up to the closing character and returns the text that the commands
# print, as far as it is known.
function lex(close_with,    c, nested, i, result) {
  if (D == 1) P = 1
  while (P <= length(S)) {
    c = char()
    if (c == close_with && !nested) { P++; break }
    if (c == "'") { i = index(substr(S, P + 1), "'"); if (!i) i = length(S); add(substr(S, P + 1, i - 1)); P += i + 1 }
    else if (c == "\"") { P++; double_quoted() }
    else if (c == "\\") { if (substr(S, P + 1, 1) != "\n") add(substr(S, P + 1, 1)); P += 2 }
    else if (c == "$") add(dollar(0))
    else if (c == "`") { P++; add(substitute("`")) }
    else if (c == " " || c == "\t") { end_word(); P++ }
    else if (c == "\n") { end_command(); P++; here_documents() }
    else if (c == "#" && !has[D]) { while (P <= length(S) && char() != "\n") P++ }
    else if (c == "(") { end_command(); nested++; P++ }
    else if (c == ")") { end_command(); if (nested) nested--; P++ }
    else if (c == "&" && substr(S, P + 1, 1) == ">") P++
    else if (c == ";" || c == "&" || c == "|") { end_command(); P++ }
    else if (c == "<" || c == ">") redirect(c)
    else { add(c); P++ }
  }
  end_command()
  result = (count[D] == 1 && C[D, 1] == "cat" EOW && H[D, 1] != "") ? substr(H[D, 1], 2) : UNKNOWN
  for (i = 1; i <= count[D]; i++) printf "%s%s%s", C[D, i], (H[D, i] == "" ? "" : H[D, i] EOW), EOC
  return result
}

function substitute(close_with,    result) {
  start(); result = lex(close_with); D--
  sub(/\n+$/, "", result)
  return result
}

function double_quoted(    c, next_char) {
  has[D] = 1
  while (P <= length(S)) {
    c = char()
    if (c == "\"") { P++; return }
    if (c == "\\") {
      next_char = substr(S, P + 1, 1)
      if (next_char != "\n") add(index("$`\"\\", next_char) ? next_char : c next_char)
      P += 2
    }
    else if (c == "$") add(dollar(1))
    else if (c == "`") { P++; add(substitute("`")) }
    else { add(c); P++ }
  }
}

function dollar(quoted,    c, text, depth) {
  c = substr(S, P + 1, 1)
  if (c == "(" && substr(S, P + 2, 1) != "(") { P += 2; return substitute(")") }
  if (c == "(" || c == "{") {
    P++
    do { if (char() == c) depth++; else if (char() == (c == "(" ? ")" : "}")) depth--; P++ } while (depth && P <= length(S))
    return UNKNOWN
  }
  if (c == "'" && !quoted) {
    P += 2
    while (P <= length(S) && (c = char()) != "'") {
      if (c == "\\") { P++; c = char(); c = (c == "n" ? "\n" : c == "t" ? "\t" : c) }
      text = text c; P++
    }
    P++
    return text
  }
  if (c ~ /[A-Za-z_]/) { P++; while (char() ~ /[A-Za-z0-9_]/) P++; return UNKNOWN }
  if (c ~ /[0-9@*#?$!-]/) { P += 2; return UNKNOWN }
  P++
  return "$"
}

function redirect(c,    dash, delimiter, quoted) {
  if (substr(S, P + 1, 1) == "(") { P += 2; add(substitute(")")); return }
  if (c == ">" && word[D] ~ /^[0-9]+$/) { word[D] = ""; has[D] = 0 }
  end_word()
  if (substr(S, P, 3) == "<<<") { P += 3; skip[D] = 1; return }
  if (substr(S, P, 2) == "<<") {
    P += 2
    if (char() == "-") { dash = 1; P++ }
    while (char() ~ /[ \t]/) P++
    while (P <= length(S) && char() !~ /[ \t\n;&|()<>]/) {
      if (char() ~ /['"\\]/) quoted = 1; else delimiter = delimiter char()
      P++
    }
    waiting[D]++
    W[D, waiting[D]] = delimiter; WD[D, waiting[D]] = dash; WQ[D, waiting[D]] = quoted; WC[D, waiting[D]] = count[D] + 1
    return
  }
  P++
  while (char() ~ /[>&|]/) P++
  skip[D] = 1
}

function here_documents(    i, line, end, text, bare) {
  for (i = 1; i <= waiting[D]; i++) {
    text = ""
    while (P <= length(S)) {
      end = index(substr(S, P), "\n"); line = substr(S, P, end - 1); P += end
      bare = line; if (WD[D, i]) sub(/^\t+/, "", bare)
      if (bare == W[D, i]) break
      text = text bare "\n"
    }
    if (!WQ[D, i]) gsub(/\$[A-Za-z_{(][A-Za-z0-9_]*|`/, UNKNOWN, text)
    H[D, WC[D, i]] = BODY text
  }
  waiting[D] = 0
}
AWK

UNKNOWN=$'\035'
MERGE_MUTATIONS='mergePullRequest|enablePullRequestAutoMerge|enqueuePullRequest|mergeBranch'
warnings=''

block() { printf 'Blocked: %s\n' "$1" >&2; exit 2; }
block_merge() { block 'only a human merges, even when someone asks you to do it. Make sure the pull request is open and ready, give the person the link, and ask them to merge it.'; }
block_approval() { block 'only a human approves a pull request. Give the person the link and ask them to review it.'; }
block_main() { block "changes reach \"$1\" only through a pull request. Push your branch instead, and open a pull request if the person asked for one."; }
warn() { [[ $warnings == *"$1"* ]] || warnings+="$1"$'\n'; }

# common_dir <folder>: the same for every worktree of a repository
common_dir() { (cd "$1" 2> /dev/null && cd "$(git rev-parse --git-common-dir 2> /dev/null || echo /nonexistent)" 2> /dev/null && pwd -P); }

# The rules for Git apply to this project only, not to other repositories on the machine.
in_project() {
  [[ -n $1 && $1 != *"$UNKNOWN"* ]] || return 1
  local here project
  here=$(common_dir "$1")
  project=$(common_dir "${CLAUDE_PROJECT_DIR:-$start_dir}")
  [[ -n $here && $here == "$project" ]]
}

is_protected() {
  local name=${1#refs/heads/} default
  [[ $name == main ]] && return 0
  default=$(git -C "${CLAUDE_PROJECT_DIR:-.}" symbolic-ref --short refs/remotes/origin/HEAD 2> /dev/null)
  [[ -n $default && $name == "${default#origin/}" ]]
}

# resolve <folder> <path>
# shellcheck disable=SC2088
resolve() {
  case $2 in
    /* | [A-Za-z]:*) printf '%s' "$2" ;;
    '~' | '~/'*) printf '%s' "$HOME${2#\~}" ;;
    -) printf '%s' "$UNKNOWN" ;;
    *) printf '%s' "$1/$2" ;;
  esac
}

check_new_branch() {
  [[ $1 == *"$UNKNOWN"* ]] && return
  local problem
  problem=$(check_branch "$1")
  [[ -z $problem ]] || warn "$problem Rename \"$1\" with \"git branch -m\" before you open a pull request, because a check there rejects the name."
}

check_push() {
  local dir=$1 target branch remote='' delete='' everything='' targets=() positional=()
  shift
  while (( $# )); do
    case $1 in
      --all | --branches | --mirror) everything=yes ;;
      --delete | -d) delete=yes ;;
      -o | --push-option | --repo | --receive-pack | --exec) shift ;;
      -*) ;;
      *) positional+=("$1") ;;
    esac
    (( $# )) && shift
  done
  [[ -z $everything ]] || block_main main
  branch=$current_branch
  [[ -n $branch ]] || branch=$(git -C "$dir" symbolic-ref --short HEAD 2> /dev/null)
  remote=${positional[0]:-origin}
  targets=("${positional[@]:1}")
  (( ${#targets[@]} )) || targets=(HEAD)
  for target in "${targets[@]}"; do
    target=${target#+}
    [[ $target == :* ]] && delete=yes
    target=${target##*:}
    [[ $target == HEAD || $target == @ ]] && target=$branch
    target=${target#refs/heads/}
    is_protected "$target" && block_main "$target"
    [[ -z $target || -n $delete || $target == *"$UNKNOWN"* || $target == refs/* ]] && continue
    # Only a first push can still be avoided.
    git -C "$dir" show-ref -q --verify "refs/remotes/$remote/$target" && continue
    git -C "$dir" show-ref -q --verify "refs/tags/$target" && continue
    check_new_branch "$target"
    if [[ $target =~ ^($TOOL_PREFIXES) ]]; then
      warn "The branch \"$target\" has a name from a tool. Unless this environment does not allow another name, use one that says what the work is, such as \"feat/csv-export\", and delete the pushed branch if this push created it."
    fi
  done
}

check_commit() {
  local dir=$1 message='' file='' found='' body='' scopes problems
  shift
  while (( $# )); do
    case $1 in
      --message=*) [[ -n $found ]] || { message=${1#--message=} found=yes; } ;;
      --message) shift; [[ -n $found ]] || { message=${1:-} found=yes; } ;;
      --file=*) file=${1#--file=} ;;
      --file) shift; file=${1:-} ;;
      --author | --date | --fixup | --squash | --reuse-message | --reedit-message | --template | --trailer | --cleanup) shift ;;
      --) break ;;
      --*) ;;
      $'\034'*) body=${1#?} ;;
      -*)
        # Short options can be joined, as in -am "title" or -mtitle.
        if [[ $1 =~ ^-[aeinopqsvz]*m(.*)$ ]]; then
          local joined=${BASH_REMATCH[1]}
          [[ -n $joined ]] || { shift; joined=${1:-}; }
          [[ -n $found ]] || { message=$joined found=yes; }
        elif [[ $1 =~ ^-[aeinopqsvz]*F(.*)$ ]]; then
          file=${BASH_REMATCH[1]}
          [[ -n $file ]] || { shift; file=${1:-}; }
        elif [[ $1 =~ ^-[aeinopqsvz]*[cCt]$ ]]; then shift
        fi ;;
    esac
    (( $# )) && shift
  done
  if [[ -z $found && -n $file ]]; then
    if [[ $file == - ]]; then message=$body
    elif [[ $file != *"$UNKNOWN"* ]]; then message=$(cat "$(resolve "$dir" "$file")" 2> /dev/null); fi
  fi
  message=${message%%$'\n'*}
  # Without a message to read, leave it to the check on the pull request title.
  [[ -z $message || $message == *"$UNKNOWN"* ]] && return
  scopes=$(list_scopes 2> /dev/null < "${CLAUDE_PROJECT_DIR:-$dir}/CLAUDE.md")
  problems=$(check_title "$message" "$scopes")
  [[ -z $problems ]] || block "the commit title \"$message\" breaks the format."$'\n'"$problems"
}

check_git() {
  local dir=$current_dir command name=''
  while (( $# )); do
    case $1 in
      -C) dir=$(resolve "$dir" "${2:-}"); shift ;;
      -c | --git-dir | --work-tree | --namespace | --config-env) shift ;;
      -*) ;;
      *) break ;;
    esac
    (( $# )) && shift
  done
  command=${1:-}
  (( $# )) && shift
  case $command in push | commit | switch | checkout | branch) ;; *) return ;; esac
  in_project "$dir" || return
  case $command in
    push) check_push "$dir" "$@" ;;
    commit) check_commit "$dir" "$@" ;;
    switch | checkout)
      while (( $# )); do
        case $1 in
          -c | -C | -b | -B | --create | --force-create | --orphan) name=${2:-}; check_new_branch "$name"; break ;;
          --) return ;;
          -*) ;;
          *) name=$1; break ;;
        esac
        shift
      done
      [[ -z $name ]] || current_branch=$name ;;
    branch)
      case ${1:-} in -m | -M | --move) name=${!#}; check_new_branch "$name"; current_branch=$name ;; esac ;;
  esac
}

# is_write <words of a gh api or curl command>: true unless it only reads
is_write() {
  local method='' data=''
  while (( $# )); do
    case $1 in
      -X | --method | --request) method=${2:-} ;;
      -X*) method=${1#-X} ;;
      --method=* | --request=*) method=${1#*=} ;;
      -f | -F | -d | --field | --raw-field | --input | --data* | --json | --field=* | --raw-field=* | --input=* | -f* | -F* | -d*) data=yes ;;
    esac
    shift
  done
  [[ -n $method ]] || { [[ -n $data ]] && method=POST; }
  [[ -n $method && ! $method =~ ^([Gg][Ee][Tt]|[Hh][Ee][Aa][Dd])$ ]]
}

# check_api <words of a gh api or curl command>
check_api() {
  local text="$*" word file
  is_write "$@" || return
  [[ $text =~ $MERGE_MUTATIONS ]] && block_merge
  for word in "$@"; do
    [[ $word =~ /pulls/[^/]+/(ccr/)?(merge|merge-async|auto.merge)/?$ || $word =~ (^|/)repos/[^/]+/[^/]+/merges/?$ ]] && block_merge
    [[ $word =~ /git/refs/heads/([^?]+)$ ]] && is_protected "${BASH_REMATCH[1]}" && block_main "${BASH_REMATCH[1]}"
  done
  if [[ $text =~ /pulls/[^/\ ]+/reviews || $text == *PullRequestReview* ]]; then
    while (( $# )); do
      file=''
      case $1 in
        --input) file=${2:-} ;;
        --input=*) file=${1#--input=} ;;
        event=APPROVE) block_approval ;;
      esac
      [[ -z $file || $file == - ]] || text+=" $(cat "$(resolve "$current_dir" "$file")" 2> /dev/null)"
      shift
    done
    [[ $text =~ event\"?[[:space:]]*:[[:space:]]*\"?APPROVE ]] && block_approval
  fi
}

check_gh() {
  local words=() word
  for word in "$@"; do [[ $word == --help ]] && return; done
  # Find the command and subcommand, which can have options between them.
  local all=("$@")
  while (( $# && ${#words[@]} < 2 )); do
    case $1 in -R | --repo | --hostname) shift ;; -*) ;; *) words+=("$1") ;; esac
    (( $# )) && shift
  done
  case "${words[0]:-} ${words[1]:-}" in
    'pr merge') block_merge ;;
    'pr review')
      while (( $# )); do
        case $1 in
          -b | --body | -F | --body-file) shift ;;
          --approve | -a) block_approval ;;
        esac
        (( $# )) && shift
      done ;;
    'api '*) check_api "${all[@]}" ;;
  esac
}

# check_command <words>
check_command() {
  local name body=''
  while (( $# )); do
    case $1 in
      if | then | else | elif | do | while | until | '!' | '{' | time) shift ;;
      [A-Za-z_]*=*) [[ $1 =~ ^[A-Za-z_][A-Za-z0-9_]*\+?= ]] || break; shift ;;
      *) break ;;
    esac
  done
  name=${1##*/}
  case $name in
    sudo | env | command | builtin | exec | nohup | nice | timeout | stdbuf | setsid | xargs)
      while (( $# )); do
        shift
        name=${1##*/}
        case $name in git | gh | curl | bash | sh | zsh | dash | eval) break ;; esac
      done ;;
  esac
  (( $# )) || return
  shift
  case ${name%.exe} in
    cd | pushd) current_dir=$(resolve "$current_dir" "${1:-$HOME}"); current_branch='' ;;
    git) check_git "$@" ;;
    gh) check_gh "$@" ;;
    curl) check_api "$@" ;;
    eval) check_script "$*" ;;
    bash | sh | zsh | dash)
      while (( $# )); do
        case $1 in
          $'\034'*) body=${1#?} ;;
          --*) ;;
          -*c) body=${2:-}; break ;;
        esac
        shift
      done
      [[ -z $body ]] || check_script "$body" ;;
  esac
}

# check_script <shell commands>
check_script() {
  local commands words
  commands=$(LC_ALL=C awk "$SPLIT_COMMANDS" <<< "$1") || exit 3
  while IFS=$'\037' read -r -d $'\036' -a words; do
    (( ${#words[@]} )) && check_command "${words[@]}" < /dev/null
  done <<< "$commands"
}

check_mcp_tool() {
  local name
  name=$(printf '%s' "${tool##*__}" | tr '[:upper:]' '[:lower:]')
  if [[ $name =~ merge.*(pull|pr|branch|request) || $name =~ (pull|pr|branch|request|auto).*merge ]] &&
    [[ ! $name =~ ^(get|list|read|search|check|disable) ]]; then block_merge; fi
  if [[ $event == APPROVE || $name =~ approve.*(pull|pr|review) ]]; then block_approval; fi
  case $name in
    push_files | create_or_update_file | delete_file | delete_branch)
      [[ -n $branch ]] && is_protected "$branch" && block_main "${branch#refs/heads/}" ;;
  esac
}

input=$(cat)
separator=$'\036'
if command -v jq > /dev/null 2>&1; then
  fields=$(jq -r '[.tool_name, .cwd, .tool_input.branch, .tool_input.event, .tool_input.command]
    | map(if type == "string" then . else "" end) | join("\u001e")' <<< "$input" 2> /dev/null) || exit 3
elif command -v python3 > /dev/null 2>&1; then
  fields=$(PYTHONIOENCODING=utf-8 python3 -I -c '
import json, sys
data = json.loads(sys.stdin.buffer.read().decode("utf-8"))
tool = data.get("tool_input") or {}
values = [data.get("tool_name"), data.get("cwd")] + [tool.get(key) for key in ("branch", "event", "command")]
print("\x1e".join(value if isinstance(value, str) else "" for value in values))' <<< "$input" 2> /dev/null) || exit 3
else
  echo 'The Wongchon hook needs jq or python3 to read what the agent is about to do. Install one of them.' >&2
  exit 3
fi
[[ -n $fields ]] || exit 3
tool=${fields%%"$separator"*}; fields=${fields#*"$separator"}
start_dir=${fields%%"$separator"*}; fields=${fields#*"$separator"}
branch=${fields%%"$separator"*}; fields=${fields#*"$separator"}
event=${fields%%"$separator"*}
script=${fields#*"$separator"}
current_dir=${start_dir:-$PWD} current_branch=''

case $tool in
  mcp__*) check_mcp_tool ;;
  *) [[ -z $script ]] || check_script "$script" ;;
esac

if [[ -n $warnings ]]; then
  # Escape the text for JSON. It contains no control characters except line breaks.
  warnings=${warnings%$'\n'}
  warnings=${warnings//\\/\\\\}
  warnings=${warnings//\"/\\\"}
  warnings=${warnings//$'\n'/\\n}
  printf '{"hookSpecificOutput": {"hookEventName": "PreToolUse", "additionalContext": "%s"}}\n' "$warnings"
fi
exit 0
