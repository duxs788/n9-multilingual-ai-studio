"""Pure subtitle parsing, validation and export."""
import csv
import io
import json
import re

def timestamp(seconds):
    ms = round(max(0, float(seconds)) * 1000)
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def seconds(value):
    h, m, s, ms = map(int, re.split("[:,.]", value.strip()))
    if m >= 60 or s >= 60 or ms >= 1000:
        raise ValueError("Invalid timestamp")
    return h*3600 + m*60 + s + ms/1000

def parse_srt(content):
    rows = []
    for block in re.split(r"\n\s*\n", content.strip().replace("\r\n","\n").lstrip("\ufeff")):
        lines = block.splitlines()
        if not lines: continue
        if lines[0].strip().isdigit(): lines = lines[1:]
        if not lines or "-->" not in lines[0]: raise ValueError("Invalid SRT block")
        a,b = lines[0].split("-->",1)
        rows.append({"start": seconds(a), "end": seconds(b.split()[0]), "text":"\n".join(lines[1:])})
    return validate(rows)

def validate(rows):
    result = []
    for i,row in enumerate(rows, 1):
        start,end = float(row["start"]),float(row["end"])
        if not (0 <= start < end < float("inf")):
            raise ValueError(f"Invalid timing in segment {i}")
        result.append({"start":start,"end":end,"text":str(row["text"])})
    return result

def export(rows, fmt):
    rows=validate(rows)
    if fmt=="srt":
        return "".join(f"{i}\n{timestamp(r['start'])} --> {timestamp(r['end'])}\n{r['text']}\n\n" for i,r in enumerate(rows,1))
    if fmt=="txt": return "\n".join(r["text"] for r in rows)
    if fmt=="json": return json.dumps(rows, ensure_ascii=False, indent=2)
    if fmt=="csv":
        buf=io.StringIO()
        w=csv.DictWriter(buf, fieldnames=["start","end","text"])
        w.writeheader()
        w.writerows(rows)
        return buf.getvalue()
    raise ValueError("Unsupported format")
