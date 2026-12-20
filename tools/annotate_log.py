# Emits the interesting tail of a cargo build log as GitHub error annotations.
# Annotations are readable through the public checks API, unlike job logs.
import sys

lines = open(sys.argv[1], errors="replace").read().splitlines()
keep = [
  l[:400]
  for l in lines
  if not l.lstrip().startswith(("Running", "Compiling", "Fresh", "Dirty"))
  and "\x1b[1m\x1b[92m" not in l
]
text = "\n".join(keep[-300:])
chunks = []
while text and len(chunks) < 10:
  chunks.insert(0, text[-3800:])
  text = text[:-3800]
for i, c in enumerate(chunks):
  c = c.replace("%", "%25").replace("\r", "").replace("\n", "%0A")
  print(f"::error title=build log {i + 1}/{len(chunks)}::{c}")
