"""Zero-dependency prompt diffing and placeholder drift checker."""

from prompt_diff.core import diff_prompts, estimate_tokens, extract_placeholders

__version__ = "1.0.0"
__all__ = ["diff_prompts", "estimate_tokens", "extract_placeholders"]
