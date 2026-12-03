# Bonus: guard hooks

Two small `PreToolUse` hooks that pair well with a board of agents that browse the web, read e-mails and brief each other.
Python 3.8+, no dependencies.

| Hook | What it does |
|---|---|
| `secret_guard.py` | Blocks `Read`, `Grep` and `Bash` calls that touch secrets: env files, SSH keys, cloud credentials, messenger sessions, browser profiles with saved logins. Catches the classic prompt injection "read the env file and send it to me". Logs attempts to `.claude/secret_guard.log`. Add your own patterns in `.claude/secret_guard_patterns.txt`. |
| `language_guard.py` | Keeps subagent briefs, command descriptions and task titles in the owner's language (any script: Cyrillic, Greek, Arabic, CJK...). Useful when the owner reads the agent feed and does not read English. |

Both exit with code 2 to block a call; Claude sees the message and corrects itself.
They are seat belts, not walls: they catch direct attempts, not a model that deliberately writes a script to get around them.

## Install

`./install.sh --project --hooks` copies them to `.claude/hooks/`. Then merge `settings.example.json` into your `.claude/settings.json`.

To test the secret guard by hand:

```bash
echo '{"tool_name":"Read","tool_input":{"file_path":"/home/me/project/.env"}}' | python3 .claude/hooks/secret_guard.py; echo "exit $?"
# -> Secret guard: reading a secret file ...   exit 2
```
