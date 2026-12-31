"""CLI entry point for prompt-diff."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from prompt_diff.core import diff_prompts


def main() -> None:
    parser = argparse.ArgumentParser(description="Diff two LLM prompt files and detect placeholder drift.")
    parser.add_argument("old_file", help="Path to previous prompt file")
    parser.add_argument("new_file", help="Path to updated prompt file")
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    parser.add_argument("--fail-on-var-drift", action="store_true", help="Exit 1 if template variables changed")
    args = parser.parse_args()

    old_path, new_path = Path(args.old_file), Path(args.new_file)
    report = diff_prompts(
        old_path.read_text(encoding="utf-8"),
        new_path.read_text(encoding="utf-8"),
        old_label=str(old_path),
        new_label=str(new_path),
    )

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"Tokens: {report['old_tokens']} -> {report['new_tokens']} (delta: {report['token_delta']:+d})")
        if report["placeholders_added"]:
            print(f"Added placeholders  : {', '.join(report['placeholders_added'])}")
        if report["placeholders_removed"]:
            print(f"Removed placeholders: {', '.join(report['placeholders_removed'])}")
        if report["unified_diff"]:
            print("\n" + str(report["unified_diff"]))
        else:
            print("No differences found.")

    drift = bool(report["placeholders_added"] or report["placeholders_removed"])
    sys.exit(1 if (args.fail_on_var_drift and drift) else 0)


if __name__ == "__main__":
    main()
