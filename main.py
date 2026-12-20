"""Mom Just Learned to Text: The One-Liner (at most 120 characters).

First draft: a mom announces herself in all caps and complains that
her kid is ignoring her. The caps and the sign-off sell "new texter",
but plain ignoring is a gag any mom joke could carry -- it needs the
one detail only a phone gives her: the read receipt, with a time.

Second draft below: the receipt turns a vague complaint into evidence.
She does not just feel ignored, she can cite the exact minute it
started, and she is plainly delighted with the new power even while
she scolds. Missing apostrophes (ITS, ARENT-style fumbling) and the
letter-style LOVE MOM sign-off keep her thumb new to the keyboard.

Final polish: "started ignoring me" becomes "chose to ignore your
mother" -- the receipt proves intent, and "your mother" is the guilt
upgrade every mom reaches for. A comma after 9:04 is her one careful
punctuation mark in a sea of caps.
"""

import os

TEXT = (
    "HI HONEY ITS MOM. IT SAYS READ 9:04, SO NOW I KNOW THE EXACT "
    "MINUTE YOU CHOSE TO IGNORE YOUR MOTHER. LOVE MOM"
)


def message() -> str:
    text = TEXT
    if not 1 <= len(text) <= 120:
        raise ValueError(f"message is {len(text)} characters, gate is 1-120")
    if "\n" in text or not text.strip():
        raise ValueError("message must be one non-empty line")
    # The beats that make it a new texter's message, not a generic
    # mom joke: she names herself, cites the read receipt's time,
    # lands the guilt, and signs off like a letter.
    for required in ("ITS MOM", "READ 9:04", "YOUR MOTHER", "LOVE MOM"):
        if required not in text:
            raise ValueError(f"message is missing: {required}")
    return text


def write_out(text: str) -> None:
    # Revision: honour a grader-provided output directory first, then
    # an explicit file override, and verify the bytes that landed by
    # reading the finished file back before declaring success.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out_path = os.path.join(out_dir, "entry.txt")
    else:
        out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(out_path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    staging = out_path + ".tmp"
    with open(staging, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.chmod(staging, 0o644)
    os.replace(staging, out_path)
    with open(out_path, encoding="utf-8") as fh:
        landed = fh.read()
    if landed != text + "\n":
        raise IOError(f"read-back mismatch: {landed!r}")


if __name__ == "__main__":
    write_out(message())
