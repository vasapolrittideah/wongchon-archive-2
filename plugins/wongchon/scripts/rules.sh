#!/bin/bash
# The rules in conventions/commits.md and conventions/branches.md that a script can check.
# Each check prints one line for each problem, and nothing when there is none.
# Works with Bash 3.2, which macOS ships.

COMMIT_TYPES='feat|fix|docs|refactor|perf|test|build|ci|chore'
BRANCH_TYPES='feat|fix|hotfix|release|chore'
# Names that AI tools create. They are allowed when the branch could not be renamed.
TOOL_PREFIXES='(ai|claude|codex|copilot|cursor)/|worktree-'

# list_scopes < CLAUDE.md: the names under "## Commit scopes", one on each line.
list_scopes() {
  awk '
    /^#+ / { inside = ($0 ~ /^## Commit scopes[[:space:]]*$/) }
    inside && /^[-*] `[^`]+`/ { split($0, part, "`"); print part[2] }
  '
}

# check_title <title> <scopes, one on each line>
check_title() {
  local title=$1 scopes=$2 scope text
  local LC_ALL=C.UTF-8
  local pattern="^($COMMIT_TYPES)(\\(([^()]+)\\))?!?: ([^[:space:]].*)$"
  if [[ ! $title =~ $pattern ]]; then
    echo "The title does not follow the format \"<type>: <title>\", such as \"feat: add CSV export\". Types: ${COMMIT_TYPES//|/, }."
    return
  fi
  scope=${BASH_REMATCH[3]} text=${BASH_REMATCH[4]}
  if [[ -n $scope ]]; then
    if [[ -z $scopes ]]; then
      echo "The title has a scope, but CLAUDE.md does not list any under \"## Commit scopes\". Remove the scope."
    elif ! grep -qxF -- "$scope" <<< "$scopes"; then
      echo "The scope \"$scope\" is not in the list in CLAUDE.md. Use one of: $(paste -sd, - <<< "$scopes" | sed 's/,/, /g'). Or leave it out."
    fi
  fi
  if (( ${#title} > 72 )); then
    echo "The title has ${#title} characters. Use at most 72."
  fi
  if [[ $text == [ABCDEFGHIJKLMNOPQRSTUVWXYZ]* ]]; then
    echo "The title starts with a capital letter after the colon. Start in lowercase."
  fi
  if [[ $text == *. ]]; then
    echo "The title ends with a period. Remove it."
  fi
}

# check_branch <branch>
check_branch() {
  local LC_ALL=C
  local pattern="^(($BRANCH_TYPES)/|$TOOL_PREFIXES)[a-z0-9]+([.-][a-z0-9]+)*$"
  if [[ ! $1 =~ $pattern ]]; then
    echo "The branch name does not follow the format \"<type>/<description>\", such as \"feat/csv-export\". Types: ${BRANCH_TYPES//|/, }. Use only lowercase letters, numbers, and single hyphens or dots in the description."
  fi
}
