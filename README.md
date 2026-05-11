# Client Ready Copy Skill

Client Ready Copy is an agent skill for polishing client-facing writing without sanding away the useful work an AI assistant can do.

AI-assisted writing is often clearer, more complete, and more useful after revision, but client-facing material can still carry distracting artifacts: repeated long dashes, odd copy-paste line breaks, excessive blank lines, generic business filler, markdown leftovers, and sentences that feel overproduced. Those details do not prove anything about quality, but they can make a document, email, proposal, or website feel less personally reviewed.

This skill helps agents prepare publishable business communication by preserving the substance and improving the presentation. It focuses on clarity, formatting, tone, and audience fit. It is not designed to bypass, fool, or optimize for AI detection systems.

## What It Does

- Cleans up pasted text artifacts, including hard-wrapped lines, extra spaces, invisible characters, and excessive blank lines.
- Flags repeated long dash usage so the agent can rewrite punctuation in context.
- Reviews generic transitions and business filler such as "it's worth noting," "leverage," "robust," and "seamless."
- Preserves facts, commitments, names, dates, prices, legal meaning, links, and technical claims.
- Guides the agent toward direct, natural, client-ready copy for emails, websites, reports, proposals, and marketing content.
- Includes a small standard-library Python helper for deterministic plain-text scanning and normalization.

## Repository Layout

```text
client-ready-copy-skill/
  client-ready-copy/
    SKILL.md
    agents/
      openai.yaml
    scripts/
      client_text_polish.py
  README.md
  LICENSE
  .gitignore
```

The `client-ready-copy/` directory is the actual skill package. Everything outside that folder is repository documentation and metadata.

## Installation

### Codex-style local skills

Copy the skill folder into your local agent skills directory:

```bash
mkdir -p ~/.agents/skills
cp -R client-ready-copy ~/.agents/skills/
```

Restart the app or agent session if new skills are only discovered at startup.

### Claude Code-style local skills

Copy the same skill folder into Claude's local skills directory:

```bash
mkdir -p ~/.claude/skills
cp -R client-ready-copy ~/.claude/skills/
```

Then restart Claude Code if needed so it can discover the new skill.

### Project-local installation

For teams that keep skills with a specific project, copy the folder into that project's skill location, if your agent supports project-local skills:

```bash
mkdir -p .agents/skills
cp -R client-ready-copy .agents/skills/
```

Use the location your coding app expects. The important part is that the installed skill directory contains `SKILL.md` at its root.

## Usage

Ask your agent to use the skill when preparing client-facing copy:

```text
Use $client-ready-copy to polish this email before I send it to the client.
```

```text
Use $client-ready-copy to clean up this pasted proposal section and keep the meaning intact.
```

```text
Use $client-ready-copy to review this landing page copy for formatting artifacts and generic phrasing.
```

## Helper Script

The included script scans plain text files for deterministic issues:

```bash
cd client-ready-copy
python3 scripts/client_text_polish.py path/to/file.txt
```

Print a normalized version to stdout:

```bash
python3 scripts/client_text_polish.py --fix path/to/file.txt
```

Update a file in place:

```bash
python3 scripts/client_text_polish.py --fix --in-place path/to/file.txt
```

Dash conversion is intentionally opt-in because punctuation can carry meaning:

```bash
python3 scripts/client_text_polish.py --fix --normalize-dashes path/to/file.txt
```

The script is a cleanup aid, not a replacement for editorial judgment.

## Safety Notes

- Do not use this skill to bypass, fool, or optimize for AI detection systems.
- Do use it to improve clarity, formatting, tone, and client trust.
- Review any in-place edits before sending or publishing.
- Keep the skill folder portable by avoiding absolute local paths in instructions and scripts.

## License

MIT
