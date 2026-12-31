# prompt-diff-cli

[![CI](https://github.com/ariaesm/prompt-diff-cli/actions/workflows/ci.yml/badge.svg)](https://github.com/ariaesm/prompt-diff-cli/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen.svg)](#)

A **zero-dependency Python CLI** for comparing LLM prompt versions: shows a clean unified diff, script-aware token delta (English & Persian), and flags `{var}` / `{{ var }}` template placeholder drift in CI.

## Usage

```bash
PYTHONPATH=src python3 -m prompt_diff.cli prompts/v1.txt prompts/v2.txt --fail-on-var-drift
PYTHONPATH=src python3 -m prompt_diff.cli prompts/v1.txt prompts/v2.txt --json
```

## License

MIT © Aria Esmaeilzadeh
