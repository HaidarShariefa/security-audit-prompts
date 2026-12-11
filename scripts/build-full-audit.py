#!/usr/bin/env python3
"""Builds prompts/full-audit.md and updates the README from the module repos.

The checks live in the module repos (secrets-audit, auth-access-audit, ai-app-audit, supply-chain-audit, injection-audit, business-logic-audit).
This script copies their "STEP 2: CHECKS" sections between prompts/parts/head.md and
prompts/parts/tail.md, so the combined prompt never drifts from the originals.

Usage:  python scripts/build-full-audit.py [--modules-dir PATH]
By default it expects the module repos next to this one (../secrets-audit, ...).
"""
import argparse
import pathlib
import re
import sys

MODULES = [
    ("secrets-audit", "MODULE 1: SECRETS"),
    ("auth-access-audit", "MODULE 2: AUTHENTICATION AND ACCESS CONTROL"),
    ("ai-app-audit", "MODULE 3: AI / LLM FEATURES (only if the project uses an LLM)"),
    ("supply-chain-audit", "MODULE 4: SUPPLY CHAIN (dependencies, CI, containers)"),
    ("injection-audit", "MODULE 5: INJECTION AND UNSAFE INPUT (queries, commands, pages, files, URLs)"),
    ("business-logic-audit", "MODULE 6: BUSINESS LOGIC (prices, coupons, races, workflows, payments, limits)"),
]

root = pathlib.Path(__file__).resolve().parent.parent
parser = argparse.ArgumentParser()
parser.add_argument("--modules-dir", type=pathlib.Path, default=root.parent)
args = parser.parse_args()


def checks_of(repo: str) -> str:
    text = (args.modules_dir / repo / "prompts" / "audit.md").read_text(encoding="utf-8")
    m = re.search(r"^# STEP 2: CHECKS\n(.*?)(?=^# STEP 3)", text, flags=re.S | re.M)
    if not m:
        sys.exit(f"{repo}: could not find the STEP 2 section")
    body = m.group(1).strip()
    # drop the module's own intro line ("Run every check below...") and keep the checks
    first_check = body.index("## ")
    return body[first_check:]


parts = root / "prompts" / "parts"
head = (parts / "head.md").read_text(encoding="utf-8").strip()
tail = (parts / "tail.md").read_text(encoding="utf-8").strip()
sections = [f"# {title}\n\n{checks_of(repo)}" for repo, title in MODULES]
prompt = "\n\n".join([head, *sections, tail]) + "\n"

if "```" in prompt:
    sys.exit("The combined prompt must not contain triple backticks.")

(root / "prompts" / "full-audit.md").write_text(prompt, encoding="utf-8", newline="\n")

START, END = "<!-- PROMPT:START -->", "<!-- PROMPT:END -->"
readme = root / "README.md"
text = readme.read_text(encoding="utf-8")
if START not in text or END not in text:
    sys.exit("README.md is missing the PROMPT:START / PROMPT:END markers.")
block = f"{START}\n````text\n{prompt.strip()}\n````\n{END}"
readme.write_text(re.sub(re.escape(START) + ".*?" + re.escape(END), lambda m: block, text, flags=re.S), encoding="utf-8", newline="\n")

print(f"prompts/full-audit.md and README.md updated ({len(prompt.splitlines())} lines).")
