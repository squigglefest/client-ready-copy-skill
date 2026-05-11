#!/usr/bin/env python3
"""Scan and optionally normalize client-facing plain text."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


PHRASE_PATTERNS = [
    (re.compile(r"\bit'?s worth noting\b", re.I), "it's worth noting"),
    (re.compile(r"\bit is worth noting\b", re.I), "it is worth noting"),
    (re.compile(r"\bin today'?s landscape\b", re.I), "in today's landscape"),
    (re.compile(r"\bnot only\b.{0,120}\bbut also\b", re.I | re.S), "not only...but also"),
    (re.compile(r"\bultimately\b", re.I), "ultimately"),
    (re.compile(r"\bdelve(?:s|d|ing)?\b", re.I), "delve"),
    (re.compile(r"\bleverage(?:s|d|ing)?\b", re.I), "leverage"),
    (re.compile(r"\bseamless(?:ly)?\b", re.I), "seamless"),
    (re.compile(r"\brobust(?:ly)?\b", re.I), "robust"),
    (re.compile(r"\btailored?\b", re.I), "tailored"),
    (re.compile(r"\bcomprehensive(?:ly)?\b", re.I), "comprehensive"),
    (re.compile(r"\bgame-changer\b", re.I), "game-changer"),
    (re.compile(r"\bunlock(?:s|ed|ing)?\b", re.I), "unlock"),
    (re.compile(r"\belevate(?:s|d|ing)?\b", re.I), "elevate"),
    (re.compile(r"\bensure that\b", re.I), "ensure that"),
    (re.compile(r"\bit is important to note\b", re.I), "it is important to note"),
    (re.compile(r"\bcould potentially\b", re.I), "could potentially"),
    (re.compile(r"\bmay help to\b", re.I), "may help to"),
]


def normalize_text(text: str, *, normalize_dashes: bool = False) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = text.replace("\u00a0", " ")
    text = text.replace("\u200b", "")
    if normalize_dashes:
        text = text.replace("\u2014", " - ")
        text = text.replace("\u2013", "-")
    text = re.sub(r"[ \t]+$", "", text, flags=re.MULTILINE)
    text = re.sub(r"[ \t]{2,}", " ", text)
    text = unwrap_hard_wrapped_paragraphs(text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def unwrap_hard_wrapped_paragraphs(text: str) -> str:
    blocks = re.split(r"(\n\s*\n)", text)
    normalized: list[str] = []

    for block in blocks:
        if not block or re.fullmatch(r"\n\s*\n", block):
            normalized.append(block)
            continue

        lines = block.splitlines()
        if should_preserve_lines(lines):
            normalized.append(block)
            continue

        if len(lines) > 1 and all(line.strip() for line in lines) and not looks_like_address_or_signature(lines):
            normalized.append(" ".join(line.strip() for line in lines))
        else:
            normalized.append(block)

    return "".join(normalized)


def should_preserve_lines(lines: list[str]) -> bool:
    markers = (
        "- ",
        "* ",
        "+ ",
        "> ",
        "#",
        "|",
    )
    numbered = re.compile(r"^\s*\d+[.)]\s+")
    return any(
        line.startswith(markers)
        or numbered.match(line)
        or line.startswith("    ")
        or "\t" in line
        for line in lines
    )


def looks_like_address_or_signature(lines: list[str]) -> bool:
    stripped = [line.strip() for line in lines if line.strip()]
    if not stripped:
        return False

    short_lines = sum(1 for line in stripped if len(line) <= 42)
    comma_lines = sum(1 for line in stripped if line.endswith(","))
    contact_lines = sum(
        1
        for line in stripped
        if re.search(r"(@|www\.|https?://|\b(?:tel|phone|mobile|cell|office):)", line, re.I)
    )
    signoff = bool(re.match(r"^(thanks|thank you|best|regards|sincerely|cheers),?$", stripped[0], re.I))
    return short_lines >= max(2, len(stripped) - 1) and (comma_lines or contact_lines or signoff)


def scan(text: str) -> list[str]:
    issues: list[str] = []
    lines = text.splitlines()

    dash_count = text.count("\u2014") + text.count("\u2013")
    if dash_count:
        issues.append(f"Found {dash_count} long dash character(s).")

    if re.search(r"[ \t]+$", text, flags=re.MULTILINE):
        issues.append("Found trailing whitespace.")

    if "\u00a0" in text:
        issues.append("Found nonbreaking spaces.")

    if "\u200b" in text:
        issues.append("Found zero-width spaces.")

    if re.search(r"\n{3,}", text):
        issues.append("Found excessive blank lines.")

    hard_wraps = 0
    for prev, cur in zip(lines, lines[1:]):
        if (
            prev.strip()
            and cur.strip()
            and not should_preserve_lines([prev, cur])
            and not re.search(r"[.!?:;)]$", prev.strip())
        ):
            hard_wraps += 1
    if hard_wraps:
        issues.append(f"Found {hard_wraps} possible hard-wrapped line break(s).")

    found = [label for pattern, label in PHRASE_PATTERNS if pattern.search(text)]
    if found:
        issues.append("Review phrasing: " + ", ".join(sorted(set(found))) + ".")

    markdown_heading_count = sum(1 for line in lines if line.startswith("###"))
    if markdown_heading_count:
        issues.append(f"Found {markdown_heading_count} markdown level-3 heading marker(s).")

    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--fix", action="store_true", help="print normalized text")
    parser.add_argument("--in-place", action="store_true", help="write normalized text back to the file")
    parser.add_argument("--normalize-dashes", action="store_true", help="convert em/en dashes during normalization")
    args = parser.parse_args()

    if args.in_place and not args.fix:
        parser.error("--in-place requires --fix")

    if not args.path.exists():
        print(f"Missing file: {args.path}", file=sys.stderr)
        return 2

    text = args.path.read_text(encoding="utf-8")
    if args.fix or args.in_place:
        fixed = normalize_text(text, normalize_dashes=args.normalize_dashes)
        if args.in_place:
            args.path.write_text(fixed, encoding="utf-8")
        else:
            sys.stdout.write(fixed)
        return 0

    issues = scan(text)
    if not issues:
        print("No deterministic formatting or common AI-style artifacts found.")
        return 0

    for issue in issues:
        print(f"- {issue}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
