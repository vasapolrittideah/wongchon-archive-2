#!/bin/bash
# Tests for plugins/wongchon/scripts/check_agent_actions.py
# shellcheck disable=SC2016
cd "$(dirname "${BASH_SOURCE[0]}")/.." || exit 1
scripts=$PWD/plugins/wongchon/scripts
tmp=$(cd "$(mktemp -d)" && pwd -P)
trap 'rm -rf "$tmp"' EXIT
export GIT_CONFIG_GLOBAL=/dev/null GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@example.com GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@example.com

make_repo() {
  git init -q --bare "$tmp/$1.git"
  git init -q -b main "$tmp/$1"
  printf '# Shop\n\n## Commit scopes\n\n- `git`: branches\n' > "$tmp/$1/CLAUDE.md"
  mkdir "$tmp/$1/sub"
  git -C "$tmp/$1" add -A
  git -C "$tmp/$1" commit -q -m 'chore: start'
  git -C "$tmp/$1" remote add origin "$tmp/$1.git"
  git -C "$tmp/$1" push -q -u origin main 2> /dev/null
}
make_repo project
make_repo other
git -C "$tmp/project" worktree add -q -b feat/tree "$tmp/tree"
git -C "$tmp/project" switch -q -c feat/a
printf 'Bad title\n' > "$tmp/project/bad.txt"
printf 'fix: good title\n' > "$tmp/project/good.txt"
printf '{"event": "APPROVE"}' > "$tmp/project/approve.json"
export CLAUDE_PROJECT_DIR=$tmp/project

passed=0 failed=0
# run <block|warn|allow> <text in the message> <name> <hook input>
run() {
  local output status got
  output=$(printf '%s' "$4" | python3 "$scripts/check_agent_actions.py" 2>&1)
  status=$?
  case $status in 0) got=allow; [[ $output == *additionalContext* ]] && got=warn ;; 2) got=block ;; *) got="exit $status" ;; esac
  if [[ $got == "$1" && $output == *"$2"* && ( $got != allow || -z $output ) ]]; then passed=$((passed + 1)); else
    failed=$((failed + 1))
    printf 'FAILED: expected %s, got %s: %s\n%s\n\n' "$1" "$got" "$3" "$output"
  fi
}
in_dir=$tmp/project
bash_tool() { run "$1" "$2" "$3" "$(jq -n --arg c "$3" --arg d "$in_dir" '{tool_name: "Bash", cwd: $d, tool_input: {command: $c}}')"; }
merge() { bash_tool block 'human merges' "$1"; }
approve() { bash_tool block 'human approves' "$1"; }
main() { bash_tool block 'pull request' "$1"; }
commit() { bash_tool block "$1" "$2"; }
warn() { bash_tool warn "$1" "$2"; }
allow() { bash_tool allow '' "$1"; }
mcp() { run "$1" "$2" "$3 $4" "$(jq -n --arg t "$3" --argjson i "$4" --arg d "$in_dir" '{tool_name: $t, cwd: $d, tool_input: $i}')"; }

# Merging
merge 'gh pr merge 5 --squash'
merge 'gh pr merge --auto'
merge 'gh -R a/b pr merge 5'
merge 'gh pr -R a/b merge 5'
merge 'git push && gh pr merge 5'
merge 'if true; then gh pr merge 5; fi'
merge 'for n in 1 2; do gh pr merge $n; done'
merge '(gh pr merge 5)'
merge 'echo $(gh pr merge 5)'
merge 'echo "`gh pr merge 5`"'
merge 'GH_TOKEN=x gh pr merge 5'
merge 'env GH_TOKEN=x timeout 5 gh pr merge 5'
merge '/usr/bin/gh pr merge 5'
merge "bash -c 'gh pr merge 5'"
merge "bash -lc \"gh pr merge 5\""
merge 'eval "gh pr merge 5"'
merge $'bash <<EOF\ngh pr merge 5\nEOF'
merge $'gh pr \\\n  merge 5'
merge $'cat > notes.md <<\'EOF\'\nsome text\nEOF\ngh pr merge 5'
merge $'cat <<-EOF\n\ttext\n\tEOF\ngh pr merge 5'
merge 'echo 5 | xargs gh pr merge'
merge 'gh api -X PUT repos/a/b/pulls/5/merge'
merge 'gh api repos/a/b/pulls/5/merge --method=PUT -f merge_method=squash'
merge 'gh api -XPUT repos/a/b/pulls/5/merge'
merge 'gh api repos/a/b/pulls/5/merge-async -X POST'
merge 'gh api repos/a/b/pulls/5/ccr/auto_merge -X PUT -f merge_method=squash'
merge 'gh api repos/a/b/merges -f base=main -f head=feat/a'
merge "gh api graphql -f query='mutation { mergePullRequest(input: {}) { clientMutationId } }'"
merge "gh api graphql -f query='mutation { enablePullRequestAutoMerge(input: {}) { clientMutationId } }'"
merge 'curl -X PUT https://api.github.com/repos/a/b/pulls/5/merge'
merge "curl https://api.github.com/graphql -d '{\"query\": \"mutation { mergePullRequest }\"}'"

# Approving
approve 'gh pr review 5 --approve'
approve 'gh pr review 5 -a -b "Looks good"'
approve 'gh api repos/a/b/pulls/5/reviews -f event=APPROVE'
approve 'gh api repos/a/b/pulls/5/reviews/9/events -f event=APPROVE'
approve 'gh api repos/a/b/pulls/5/reviews --input approve.json'
approve $'gh api repos/a/b/pulls/5/reviews --input - <<EOF\n{"event": "APPROVE"}\nEOF'

# Pushing to main
main 'git push origin main'
main 'git push origin HEAD:main'
main 'git push origin feat/a:refs/heads/main'
main 'git push --force origin +main'
main 'git push -o ci.skip origin main'
main 'git push origin --delete main'
main 'git push origin :main'
main 'git push --all'
main 'git push --mirror origin'
main 'git -c a.b=c push origin main'
main 'git checkout main && git push'
main 'git switch main; git push origin HEAD'
main 'cd sub && git push origin main'
main 'cd sub && cd .. && git push origin main'
main "git -C $tmp/project push origin main"
main "cd $tmp/tree && git push origin main"
main 'gh api -X PATCH repos/a/b/git/refs/heads/main -f sha=abc'
git -C "$tmp/project" switch -q main
main 'git push'
main 'git push -u origin HEAD'
allow 'git push origin feat/a'
warn 'does not follow' 'git switch -c my_branch && git push -u origin HEAD'
allow 'git switch -c feat/new && git push -u origin HEAD'
git -C "$tmp/project" switch -q feat/a

# Commit messages
commit 'format' 'git commit -m "Add export"'
commit 'format' "git commit -m 'wip'"
commit 'format' 'git commit -am "wip"'
commit 'format' 'git commit --message="wip"'
commit 'format' 'git commit -mwip'
commit 'format' 'git add -A && git commit -m "wip" && git push'
commit 'period' 'git commit -m "feat: add export."'
commit 'Use one of: git' 'git commit -m "feat(shop): add export"'
commit 'format' $'git commit -m "$(cat <<\'EOF\'\nAdd export\n\nBody\nEOF\n)"'
commit 'format' $'git commit -F - <<\'EOF\'\nAdd export\nEOF'
commit 'format' 'git commit -F bad.txt'
allow 'git commit -m "feat: add export"'
allow 'git commit -m "feat(git): add export" -m "Why it matters."'
allow $'git commit -q -m "$(cat <<\'EOF\'\nfeat: block gh pr merge\n\nAgents ran `gh pr merge` and git push origin main.\nEOF\n)"'
allow $'git commit -F - <<\'EOF\'\nfix: add export\nEOF'
allow 'git commit -F good.txt'
allow 'git commit -m "$MESSAGE"'
allow 'git commit --amend --no-edit'
allow 'git commit --fixup abc'
allow 'git commit -m "fix: แก้การคำนวณส่วนลดให้เป็นเปอร์เซ็นต์เสมอเมื่อมีคูปอง"'

# Branch names
warn 'does not follow' 'git switch -c my_branch'
warn 'does not follow' 'git checkout -b docs/readme origin/main'
warn 'does not follow' 'git branch -m Feature'
warn 'claude/bright-fox' 'git push -u origin claude/bright-fox'
warn 'does not follow' 'git push -u origin HEAD:docs/readme'
allow 'git switch -c feat/b origin/main'
allow 'git push -u origin feat/a'
git -C "$tmp/project" push -q origin feat/a:claude/old 2> /dev/null
allow 'git push origin claude/old'
allow 'git push origin --delete claude/new'

# Work that only looks similar
allow 'gh pr view 5'
allow 'gh pr merge --help'
allow 'gh api repos/a/b/pulls/5/merge'
allow 'gh api repos/a/b/pulls/5 --jq .merged'
allow 'gh pr review 5 --comment -b "Do not --approve yet"'
allow 'gh api repos/a/b/pulls/5/reviews -f event=COMMENT -f body="not an APPROVE"'
allow 'gh pr create --title "feat: a" --body "Then run gh pr merge"'
allow 'grep -rn "gh pr merge" docs'
allow 'echo "git push origin main"'
allow $'cat > notes.md <<\'EOF\'\ngh pr merge 5\ngit push origin main\nEOF'
allow 'git status # gh pr merge 5'
allow 'git fetch origin main && git merge origin/main'
allow 'git push origin main:feat/copy'
allow 'git log main'
allow 'ls'
allow ''
allow "cd $tmp/other && git push origin main"
allow "git -C $tmp/other commit -m wip"
allow 'cd /tmp && git push origin main'
in_dir=$tmp/other
allow 'git push origin main'
merge 'gh pr merge 5'
in_dir=$tmp/project

# Tools of MCP servers
mcp block 'human merges' mcp__github__merge_pull_request '{"pullNumber": 5}'
mcp block 'human merges' mcp__plugin_x_gh__merge_pull_request '{}'
mcp block 'human merges' mcp__odd-name__enable_pr_auto_merge '{}'
mcp block 'human merges' mcp__github__enable_pull_request_automerge '{}'
mcp block 'human approves' mcp__github__pull_request_review_write '{"method": "create", "event": "APPROVE"}'
mcp block 'human approves' mcp__github__approve_pull_request '{}'
mcp block 'pull request' mcp__github__push_files '{"branch": "main"}'
mcp block 'pull request' mcp__github__create_or_update_file '{"branch": "refs/heads/main"}'
mcp allow '' mcp__github__push_files '{"branch": "feat/a"}'
mcp allow '' mcp__github__pull_request_review_write '{"method": "create", "event": "COMMENT"}'
mcp allow '' mcp__github__pull_request_read '{"method": "get"}'
mcp allow '' mcp__github__create_pull_request '{"base": "main", "head": "feat/a"}'
mcp allow '' mcp__sheets__merge_cells '{}'
mcp allow '' mcp__github__get_pull_request_merge_status '{}'
mcp allow '' mcp__github__disable_pull_request_auto_merge '{}'
run block 'human merges' PowerShell '{"tool_name": "PowerShell", "tool_input": {"command": "gh pr merge 5"}}'
run allow '' Read '{"tool_name": "Read", "tool_input": {"file_path": "/a"}}'

# Input that cannot be read has to stop the action. The hook setting blocks on any failure.
run 'exit 3' '' 'broken input' '{"tool_name":'

echo "$passed passed, $failed failed"
[[ $failed -eq 0 ]]
