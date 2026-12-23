#!/bin/bash
# Checks a pull request against conventions/pull-requests.md, branches.md, and commits.md.
#
# Usage: PR_TITLE=... PR_BRANCH=... PR_BODY=... check-pull-request.sh [path to CLAUDE.md]
#
# Prints every problem and exits with 1 if there is any.
# shellcheck source=plugins/wongchon/scripts/commit-and-branch-rules.sh
source "$(dirname "${BASH_SOURCE[0]}")/commit-and-branch-rules.sh"

# check_body < description
check_body() {
  awk '
    function finish() { if (current != "" && !filled) print "The section \"## " current "\" is empty. Fill it in, or delete the heading if it is optional." }
    BEGIN {
      count = split("Why|What changed|Impact|Tradeoffs|Verification|Review focus|Screenshots", names, "|")
      for (i = 1; i <= count; i++) order[names[i]] = i
    }
    { sub(/\r$/, "") }
    /^[ ]*(```|~~~)/ { fenced = !fenced; filled = 1; next }
    fenced { next }
    {
      # Remove HTML comments, which may cover several lines.
      line = ""; rest = $0
      while (rest != "") {
        if (comment) { at = index(rest, "-->"); if (!at) break; rest = substr(rest, at + 3); comment = 0 }
        else { at = index(rest, "<!--"); if (!at) { line = line rest; break } line = line substr(rest, 1, at - 1); rest = substr(rest, at + 4); comment = 1 }
      }
    }
    line ~ /^## / {
      finish()
      current = substr(line, 4); sub(/[ \t]+$/, "", current); filled = 0
      if (!(current in order)) print "The heading \"## " current "\" is not one of the standard headings: Why, What changed, Impact, Tradeoffs, Verification, Review focus, Screenshots."
      else if (seen[current]++) print "The heading \"## " current "\" appears more than once."
      else if (order[current] < last) print "The heading \"## " current "\" is out of order. The order is: Why, What changed, Impact, Tradeoffs, Verification, Review focus, Screenshots."
      else last = order[current]
      next
    }
    line ~ /^[ \t]*([-*+]|[0-9]+\.)[ \t]+\[[ xX]\]/ { boxes = 1 }
    line ~ /claude\.ai\/(code\/session|chat\/|share\/)|(chatgpt|chat\.openai)\.com\/(c|share)\// { chats = 1 }
    line !~ /^[ \t]*$/ && line !~ /^#+ / && line !~ /^---+$/ && line !~ /Generated (by|with) \[Claude Code\]/ && tolower(line) !~ /^[-* \t]*(none|n\/a)\.?[ \t]*$/ { filled = 1 }
    END {
      finish()
      split("Why|What changed|Verification", required, "|")
      for (i = 1; i <= 3; i++) if (!(required[i] in seen)) print "The heading \"## " required[i] "\" is missing."
      if (boxes) print "The description has a checkbox. Write what was done as plain bullets."
      if (chats) print "The description links to an AI chat session. Remove the link."
    }
  '
}

scopes=$(list_scopes 2>/dev/null < "${1:-CLAUDE.md}")
problems=$(
  check_title "${PR_TITLE:-}" "$scopes"
  check_branch "${PR_BRANCH:-}"
  check_body <<< "${PR_BODY:-}"
)

if [[ -z $problems ]]; then
  echo "The pull request follows the rules."
  exit 0
fi

echo "The pull request breaks these rules:"
while IFS= read -r problem; do
  echo "- $problem"
  # Shown on the pull request itself. Percent signs have a meaning in workflow commands.
  if [[ -n ${GITHUB_ACTIONS:-} ]]; then echo "::error title=Pull request rules::${problem//%/%25}"; fi
done <<< "$problems"
exit 1
