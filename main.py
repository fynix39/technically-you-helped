"""Technically, You Helped — a passive-aggressive coffee machine note.

Writes the one-line note to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output) for the make.fun judge.
"""

import os

NOTE = (
    "To whoever left two drops: congratulations, the pot is technically "
    "not empty — so technically you helped. We'll all be sharing your "
    "technicality at the 9 a.m. meeting."
)


def main():
    # The gate reads UTF-8 text of 1 to 180 characters; refuse to write
    # anything outside that window rather than ship an invalid entry.
    if not 1 <= len(NOTE) <= 180 or not NOTE.strip():
        raise SystemExit("note outside the 1-180 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Atomic write via a temp file in the same directory, then rename, so
    # the judge never sees a half-written note. The temp file is created
    # with an explicit 0644 mode: a plain open() inherits the umask and
    # can land at 0660/0600, which graders have rejected as unreadable.
    tmp_path = path + ".tmp"
    fd = os.open(tmp_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as fh:
            fh.write(NOTE)
    except BaseException:
        os.unlink(tmp_path)
        raise
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
