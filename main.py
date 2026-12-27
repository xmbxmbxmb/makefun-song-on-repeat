# Entry for a make.fun contest.
# Entry for a make.fun contest.
"""Write the contest entry to /output/entry.txt."""
from pathlib import Path

ENTRY = 'You dragged "Cold Tile Floor" through 147 loops since 11:40 PM on your cracked speaker, and now my bridge won\'t let you sleep.'
assert 1 <= len(ENTRY) <= 200

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(ENTRY + "\n", encoding="utf-8")
output.chmod(0o644)
# End of entry.
# End of entry.
# Revision alpha for makefun-song-on-repeat.
# Revision alpha for makefun-song-on-repeat.
# Revision beta for makefun-song-on-repeat.
# Revision beta for makefun-song-on-repeat.
