"""make.fun one-liner entry: "Your Cat's One-Line Review of Your Life Choices".

Writes a single line — the review a cat would write about its human's
life choices, in the cat's own voice — to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Stdlib only; deterministic; no network, no randomness.

v1 (see CANDIDATES.md for the duel and the revision to v2).
REVISED to v2: "traded" replaces "quit ... for" (tighter, frames the
job change as a choice); "sunny windowsill" replaces "sunny window"
(the cat's actual perch); "blew my salmon budget" replaces "spent my
salmon money" (more indignant, implies the cat had an allocation);
"picked" replaces "chose" (shorter, more dismissive).
"""

import os

os.umask(0o022)

LINE = (
    "Judge, he traded a job with a sunny windowsill for night shifts, "
    "blew my salmon budget on oat milk, and picked a girlfriend who "
    "feeds me last. One star. Would not adopt again."
)

assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod(path, 0o644)
