"""Entry for the make.fun bounty: The One-Sentence Office Joke-Off."""

from pathlib import Path
import os

JOKE = (
    "HR scheduled a mandatory workshop on setting boundaries for Friday at "
    "6 PM, so I'm assuming you only pass if you skip it."
)


def resolve_output_path() -> Path:
    """Return /output/entry.txt in the grader sandbox, or local output/entry.txt."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"

    sandbox_dir = Path("/output")
    if sandbox_dir.is_dir() and os.access(sandbox_dir, os.W_OK):
        return sandbox_dir / "entry.txt"

    return Path("output") / "entry.txt"


def main() -> None:
    if not JOKE.strip() or not (1 <= len(JOKE) < 200):
        raise ValueError("Joke must be non-empty and under 200 characters.")

    output_path = resolve_output_path()
    if not output_path.parent.exists():
        output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(JOKE, encoding="utf-8")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
