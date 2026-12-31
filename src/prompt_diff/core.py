"""Core logic for diffing LLM prompts, token deltas, and placeholder drift."""

from __future__ import annotations

import difflib
import re
from typing import Dict, List, Set

PERSO_ARABIC_RE = re.compile(r"[\u0600-\u06FF]")
PLACEHOLDER_RE = re.compile(r"\{\{\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*\}\}|\{([a-zA-Z_][a-zA-Z0-9_]*)\}")


def estimate_tokens(text: str) -> int:
    if not text:
        return 0
    fa_chars = len(PERSO_ARABIC_RE.findall(text))
    latin_chars = len(text) - fa_chars
    return max(1, int(round((latin_chars / 4.0) + (fa_chars / 1.8))))


def extract_placeholders(text: str) -> Set[str]:
    """Extract `{var}` and `{{ var }}` template placeholders."""
    found: Set[str] = set()
    for m in PLACEHOLDER_RE.finditer(text):
        found.add(m.group(1) or m.group(2))
    return found


def diff_prompts(
    old_text: str,
    new_text: str,
    old_label: str = "old.prompt",
    new_label: str = "new.prompt",
) -> Dict[str, object]:
    """Compare two prompt versions and return unified diff, token delta, and variable drift."""
    old_tokens = estimate_tokens(old_text)
    new_tokens = estimate_tokens(new_text)

    old_vars = extract_placeholders(old_text)
    new_vars = extract_placeholders(new_text)

    unified: List[str] = list(
        difflib.unified_diff(
            old_text.splitlines(),
            new_text.splitlines(),
            fromfile=old_label,
            tofile=new_label,
            lineterm="",
        )
    )

    return {
        "old_tokens": old_tokens,
        "new_tokens": new_tokens,
        "token_delta": new_tokens - old_tokens,
        "placeholders_added": sorted(new_vars - old_vars),
        "placeholders_removed": sorted(old_vars - new_vars),
        "changed": old_text != new_text,
        "unified_diff": "\n".join(unified),
    }
