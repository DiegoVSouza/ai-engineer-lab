"""Fail if any password value present in the source session log also appears in journey.txt."""
import re
import sys

raw = open(sys.argv[1], encoding="utf-8").read().replace('\\"', '"')
secrets = set(re.findall(r'"password":"([^"]{6,})"', raw)) - {"<redacted>"}
out = open("journey.txt", encoding="utf-8").read()
hits = sum(1 for s in secrets if s in out)
print(f"distinct password values in source log: {len(secrets)}; present in journey.txt: {hits}")
sys.exit(1 if hits or not secrets else 0)
