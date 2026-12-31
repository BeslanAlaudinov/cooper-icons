"""Compare Svelte SSR output with each reference style and weight."""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))

from verify_markup import verify

if __name__ == "__main__":
    verify(["node", "test.mjs"], HERE)
