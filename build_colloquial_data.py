#!/usr/bin/env python3
"""Generate colloquial_data.js from the reading_classifications section of
spm_custom_dict.yaml. Same section-parse approach as build_spm_jyutping.py's
_parse_dict_section. The full font build writes the same file; this standalone
generator exists so data updates do not need a font rebuild."""
import io
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def parse_section(sec_name):
    out = {}
    in_sec = False
    for line in io.open(HERE / "spm_custom_dict.yaml", encoding="utf-8"):
        if re.match(r"^" + sec_name + r":", line):
            in_sec = True
            continue
        if in_sec:
            if re.match(r"^[A-Za-z_]+:", line):
                break
            m = re.match(r"^  (.+?):\s*(.+)$", line.rstrip())
            if m:
                out[m.group(1)] = m.group(2)
    return out


def main():
    raw = parse_section("reading_classifications")
    data = {}
    for word, val in raw.items():
        parts = [p.strip() for p in val.strip().strip("[]").split(",")]
        assert len(parts) == 4, (word, val)
        pos = int(parts[0])
        assert 0 <= pos < len(word), (word, val)
        data[word] = [[pos, parts[1], parts[2], parts[3]]]
    out = "const SPM_COLLOQUIAL = " + json.dumps(data, ensure_ascii=False) + ";\n"
    io.open(HERE / "colloquial_data.js", "w", encoding="utf-8").write(out)
    print("Wrote colloquial_data.js:", len(data), "words")


if __name__ == "__main__":
    main()
