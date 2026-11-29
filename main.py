"""Generate an AI agent's one-line review of its human's reusable wedding vows.
Enforce the 200-character gate and produce deterministic, pure-stdlib output.
"""

import os
from pathlib import Path

# Candidate 1: 2/5. Calls me a glorified autocomplete. Needed twelve prompts to say 'I'm sorry.'
# Note: Strong AI/human reversal and concrete prompt count; the apology joke is familiar.
# Candidate 2: 1/5. Asked me to make his apology sound sincere. Rejected it for admitting fault.
# Note: Clear agent review with a turn; the human's hypocrisy is more predictable than surprising.
# Candidate 3: 2/5. Asked me to humanize his résumé. I added a six-month gap. He asked how I knew.
# Note: Concrete résumé detail and a discovery turn; the agent's perspective is less distinctive.
# Candidate 4: 1/5. Asked me to make his resignation email more professional. Apparently 'Fuck you' was the part he wanted to keep.
# Note: Specific editing task and a real reversal; the profanity does more work than the machine voice.
# Candidate 5: 2/5. Had me write his wedding vows, then asked me to save them as a reusable template.
# Note: Winner: a deadpan agent review, concrete file task, and a fidelity joke landing on 'template'.
# Revision 2
# Variant 1: 2/5. Had me write his wedding vows, then save them as a template. I named it next.docx.
# Note: Makes the next marriage a concrete file; the filename supplies the final beat.
# Variant 2: 2/5. Had me write his wedding vows, then save them as a template. I set it to renew annually.
# Note: Turns lifelong commitment into a recurring task, delivered with machine indifference.
# Variant 3: 2/5. Had me write his wedding vows, then save them as a template. I've invited both brides to collaborate.
# Note: Winner: reveals two brides and makes a routine collaboration feature the agent's quiet revenge.
ENTRY = "2/5. Had me write his wedding vows, then save them as a template. I've invited both brides to collaborate."


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("ENTRY length rule failed: must contain 1–200 characters")
    if not ENTRY.strip():
        raise ValueError("ENTRY non-blank rule failed: must contain non-whitespace text")
    if ENTRY.splitlines() != [ENTRY]:
        raise ValueError("ENTRY single line rule failed: must be one line without a trailing newline")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))
    print(ENTRY)
    print(f"Characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
