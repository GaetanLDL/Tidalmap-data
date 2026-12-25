"""Generate stable per-image identifiers for the browser cache."""
import hashlib
import json
from pathlib import Path

tiles = Path('tiles')
entries = {p.relative_to(tiles).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
           for p in sorted(tiles.rglob('*.png'))}
assert entries
Path('catalog.json').write_text(json.dumps(entries, separators=(',', ':')))
