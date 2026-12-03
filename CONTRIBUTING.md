# Contributing

Thanks for helping the board grow. The most valuable contributions are **new countries, new languages and sharper standards**.

## Add a country lawyer
1. Copy `agents/legal/legal-de.md` to `agents/legal/legal-<code>.md`.
2. Change `name`, `description`, the country name, the official sources (gazette, regulator) and the "Know first" lists
   (laws with numbers and articles, authorities).
3. Add an empty knowledge base `templates/board/knowledge/legal/<code>.md` (copy `_template.md`).
4. Add the code to the routing list in `agents/legal/council-legal.md` and to the README.
Every law you list must be checkable in a primary source. No secondary-source-only claims.

## Add a native editor
1. Copy a close language, e.g. `agents/language/native-pl.md`.
2. Rewrite the language-specific parts: address form, number/date/currency formats, local terms, typical calques, the cliché list.
3. A native speaker should review the PR. Say so in the PR description if you are one.

## Add or change a role
- The `description` decides when Claude Code picks the agent: say what the role is and **when to use it**, with concrete triggers.
- Keep the "teeth": concrete thresholds, named methods, checklists. Vague roles ("you are a helpful expert") will not be merged.
- Reviewer roles keep the shared report format (VERDICT, Critical / Important / Improvement, conflict risks, top three).
- No brand names, personal data, private paths or vendor lock-in in agent files.

## Before you open a PR
```bash
# no personal data, secrets or private paths
grep -rnE '[A-Za-z0-9._-]+@[A-Za-z0-9-]+\.[a-z]{2,}|/home/|/Users/|sk-[A-Za-z0-9]{20}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{30}' agents templates docs hooks
# frontmatter present
for f in agents/*/*.md; do head -1 "$f" | grep -q '^---$' || echo "missing frontmatter: $f"; done
```
English only in agent files (examples in the target language are fine inside native-* editors).
