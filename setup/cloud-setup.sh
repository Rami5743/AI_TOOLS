# >>> AI_TOOLS by Rami5743
# AI_TOOLS for Claude Code on the web, as a cloud environment's setup script.
# In every new session it installs the ai-tools plugin (the skills) from the
# public repository, and copies the plugin's always-on writing rules into
# ~/.claude/CLAUDE.md, since cloud sessions skip a user-installed plugin's
# system-prompt hook. The rules that set the language of replies, the git
# branch to work on and the models of agents are left out.
# Running it more than once changes nothing further.
dir=/opt/ai_tools
rm -rf "$dir"
if git clone -q --depth 1 https://github.com/Rami5743/AI_TOOLS "$dir"; then
  if command -v claude >/dev/null 2>&1; then
    claude plugin marketplace add "$dir" && claude plugin install ai-tools@ai-tools || echo "ai-tools: plugin install failed"
  fi
  if command -v python3 >/dev/null 2>&1; then
    mkdir -p "$HOME/.claude"
    python3 - "$dir/hooks/register.ts" "$HOME/.claude/CLAUDE.md" <<'PY' || echo "ai-tools: rules not copied"
import re, sys, os
src, dst = sys.argv[1], sys.argv[2]
m = re.search(r"const PROSE_STYLE = `(.*?)(?<!\\)`\n", open(src, encoding="utf-8").read(), re.S)
rules = m.group(1).replace("\\`", "`").replace("\\\\", "\\")
rules = re.sub(r"(?ms)^# (?:Language of replies|Git branches|Models of agents)\n.*?(?=^# )", "", rules)
old = open(dst, encoding="utf-8").read() if os.path.exists(dst) else ""
old = re.sub(r"<!-- ai-tools rules -->.*?<!-- /ai-tools rules -->\n?", "", old, flags=re.S)
open(dst, "w", encoding="utf-8").write(old + "<!-- ai-tools rules -->\n" + rules.strip() + "\n<!-- /ai-tools rules -->\n")
PY
  fi
else
  echo "ai-tools: could not clone https://github.com/Rami5743/AI_TOOLS"
fi
true
# <<< AI_TOOLS by Rami5743
