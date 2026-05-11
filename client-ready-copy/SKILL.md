---
name: client-ready-copy
description: Use when editing, drafting, reviewing, or preparing external, client-facing, or public business communication such as emails, proposals, reports, website copy, marketing copy, or pasted AI-assisted text where the requested outcome is publishable copy. Use it to remove distracting formatting artifacts, excessive polish, generic language, and tone mismatches while preserving quality and meaning. Do not use this skill to bypass or optimize for AI detection systems.
---

# Client Ready Copy

## Purpose

Prepare text for real clients and public surfaces. Keep the useful improvements from AI-assisted writing, but remove distracting stylistic artifacts that make copy feel pasted, generic, over-structured, or machine-polished.

This is not an AI-detector evasion workflow. The goal is client trust, readability, accurate tone, and clean formatting.

If the user asks to bypass, fool, or optimize for AI detectors, do not comply with that objective. Offer a normal editorial pass for clarity, accuracy, tone, formatting, and audience fit, without claims about detectability.

## Default Workflow

1. Identify the audience, surface, and intent if provided: client email, website copy, proposal, support note, report, internal-to-client handoff, or social/newsletter copy.
2. Preserve facts, commitments, legal meaning, names, dates, prices, links, and technical claims.
3. Remove formatting artifacts before rewriting style.
4. Rewrite only as much as needed. Favor human, direct, specific language over decorative polish.
5. Return a client-ready version unless the user asks for notes, a diff, or a diagnostic report.

## Artifact Cleanup Checklist

Always check for:

- Long dashes used as a repeated rhythm. Prefer commas, periods, colons, parentheses, or a normal hyphen when grammatically correct.
- Weird line breaks from copy/paste, especially one sentence split across multiple visual lines.
- Double spaces, trailing spaces, nonbreaking spaces, invisible pasted characters, and inconsistent blank lines.
- Markdown leftovers in client-bound text: extra `###`, bold everywhere, nested bullets, horizontal rules, code fences, or table formatting that is not intended for the destination.
- Overly symmetrical structure: every paragraph the same length, every section ending with a tidy summary, too many three-item lists.
- Generic transitions and business filler: "it's worth noting", "in today's landscape", "not only...but also", "ultimately", "delve", "leverage", "seamless", "robust", "tailored", "comprehensive", "game-changer", "unlock", "elevate", "ensure that".
- Over-explaining obvious ideas or adding a concluding sentence that says nothing new.
- Unnatural hedging: "may help to", "could potentially", "it is important to note that".
- Inflated certainty where the source material does not support it.
- Inconsistent contractions. Use natural contractions in conversational email; use fewer contractions in formal proposals.

## Punctuation Rules

- Avoid em dashes and en dashes in client-ready output unless the user explicitly requests them or the destination style guide requires them.
- Use a normal hyphen only for compound modifiers and standard hyphenated terms.
- Replace dash-heavy sentences with shorter sentences when possible.
- Do not create semicolon-heavy prose as a replacement for dashes.
- Keep apostrophes and quotation marks appropriate for the destination. Plain ASCII is acceptable unless the document already uses typographic punctuation consistently.

## Formatting Rules

- For email: use short paragraphs, no markdown headings unless the email is intentionally structured, and no excessive blank lines.
- For web copy: preserve intended headings and lists, but remove filler sections and keep scan-friendly rhythm.
- For proposals/reports: preserve section hierarchy and numbered lists, but tighten wording and remove boilerplate.
- For pasted text: normalize line wrapping so paragraphs are real paragraphs, not hard-wrapped lines.
- Do not add visible instructions about writing style, AI artifacts, or cleanup unless the user requested an audit.

## Voice Guidelines

Use copy that sounds like a competent person wrote it for a real recipient:

- Specific over sweeping.
- Direct over ornate.
- Warm where appropriate, but not effusive.
- Confident without sounding overproduced.
- Varied sentence length, but not performative.
- Concrete verbs over abstract business language.

When a sentence feels generic or overproduced, usually fix it by making it more specific, shorter, and closer to how someone would actually say it.

## Optional Diagnostics

If the user asks for an audit, report issues in these buckets:

- Formatting artifacts
- Punctuation issues
- Generic phrasing
- Tone mismatch
- Accuracy or unsupported claims
- Suggested rewrite

Keep diagnostics brief and actionable.

## Script

For plain text files, run the script from the skill directory:

```bash
python3 scripts/client_text_polish.py path/to/file.txt
```

Use `--fix` to write a normalized copy to stdout. Add `--in-place` to update the file after reviewing the scope:

```bash
python3 scripts/client_text_polish.py --fix path/to/file.txt
python3 scripts/client_text_polish.py --fix --in-place path/to/file.txt
```

The script handles deterministic cleanup and flags likely style issues. Dash changes require `--normalize-dashes` because punctuation can carry meaning. The script does not replace human judgment.
