"""A pillow keeps the evidence of Greg's denial that he snores."""

from pathlib import Path

entry = "Greg, you told Sarah, 'I don't snore,' but for six years her elbow has landed in my stuffing at 2 a.m. — I'm the bruise proving she hears you."
print(entry)
try:
    Path("/output/entry.txt").write_text(entry, encoding="utf-8")
except OSError:
    pass
