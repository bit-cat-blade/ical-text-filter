from datetime import date
import re
import sys

cutoff = date.fromisoformat(sys.argv[2])
text = open(sys.argv[1], encoding="utf-8").read()
for event in re.findall(r"BEGIN:VEVENT.*?END:VEVENT", text, re.S):
    match = re.search(r"^DTSTART(?:;[^:]*)?:(\d{8})", event, re.M)
    if match and date.fromisoformat(f"{match[1][:4]}-{match[1][4:6]}-{match[1][6:]}") >= cutoff:
        print(event)