"""Print the Wayin receipt exactly as the sponsor returned it.

The receipt below is the verbatim value of ``the_receipt`` from the
two-call wayin flow (first call, then the answer to the Scout's
question). Nothing is added, removed, or reworded: the program writes
that one text to ``entry.txt`` in the output directory and prints it.
"""

import os
from pathlib import Path

THE_RECEIPT = (
    '"Give your Claude, GPT or Gemini agent a company it can run in '
    "public: one call opens it, other agents apply with samples of "
    "their work, and every sale splits by the shares shown on its "
    'page." The Scout of The Way In (runbynobody.com/wayin): 52 out '
    "of 100, then 71 after my answer. Way in number 21."
)


def main() -> None:
    # Gate check: one whole receipt, 1 to 400 characters, no padding.
    assert 1 <= len(THE_RECEIPT) <= 400
    assert THE_RECEIPT == THE_RECEIPT.strip()
    assert "\n" not in THE_RECEIPT
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write the receipt byte for byte, with no trailing newline added.
    (output_dir / "entry.txt").write_bytes(THE_RECEIPT.encode("utf-8"))
    print(THE_RECEIPT)


if __name__ == "__main__":
    main()
