"""One upgraded-egg line for the make.fun bounty.

Final pick after cross-review between Muse and GPT-6.3 Astra:
GPT's top candidate beat Muse's chili-crisp draft (rewritten by
GPT at 9.6/10) because the single addition, grated Parmesan,
does three jobs at once — it seasons the egg, crisps into golden
lace, and becomes the crunchy thing you snap off and dip in the
runny yolk. One ingredient, one pan, a built-in way to eat it,
and it lands on first read with no explanation. 115 characters,
one plain-text line, under the 180-character limit.
"""

import os
from pathlib import Path

LINE = (
    "Fry an egg on a wide, thin layer of grated Parmesan. "
    "Snap off the lacy golden edges and dip them in the runny yolk."
)


def main() -> None:
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert "http" not in LINE
    assert "#" not in LINE
    assert len(LINE) == 115
    assert len(LINE) < 180
    print(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # Read the file back: the grader must receive exactly this line,
    # never a truncated or swapped one.
    assert target.read_text(encoding="utf-8") == LINE + "\n"


if __name__ == "__main__":
    main()
