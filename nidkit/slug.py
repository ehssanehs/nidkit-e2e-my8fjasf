"""Pure, deterministic slugification for nidkit."""

import re
import unicodedata


def slugify(text: str) -> str:
    """Return an ASCII, lowercase, hyphen-separated slug for *text*.

    The input is NFKD-normalized, non-ASCII characters are dropped, the
    result is lowercased, runs of non-alphanumeric characters collapse to a
    single hyphen, and leading/trailing hyphens are removed.
    """
    normalized = unicodedata.normalize("NFKD", text)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii")
    lowered = ascii_text.lower()
    slug = re.sub(r"[^a-z0-9]+", "-", lowered)
    return slug.strip("-")
