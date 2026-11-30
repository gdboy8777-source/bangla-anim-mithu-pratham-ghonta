"""Shared safe-path and report helpers for V8 validators."""
from pathlib import Path

def safe_existing_file(root: Path, relative: str) -> bool:
    """Return True only for an existing regular file resolved inside root (no traversal/symlink escape)."""
    if not isinstance(relative, str) or not relative.strip():
        return False
    candidate = Path(relative)
    if candidate.is_absolute():
        return False
    base = root.resolve()
    resolved = (base / candidate).resolve()
    try:
        resolved.relative_to(base)
    except ValueError:
        return False
    return resolved.is_file()
