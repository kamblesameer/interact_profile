"""Check content.json before deploy. Errors stop the deploy; warnings are printed only."""
import json, sys

NEED = {"name": str, "headline": str, "years": str, "pitch": dict, "stats": list,
        "ai": dict, "cases": dict, "jobs": list, "skillAreas": list}


def check(c):
    err, warn = [], []
    for k, t in NEED.items():
        if not isinstance(c.get(k), t):
            err.append(f'"{k}" must be a {t.__name__}')
    if err:
        return err, warn
    areas, cases = c["skillAreas"], c["cases"]
    if len(areas) > 7:
        err.append(f"skillAreas has {len(areas)} entries; the charts have colours for 7")
    short = c.get("skillShort")
    if short and len(short) != len(areas):
        warn.append(f"skillShort has {len(short)} labels but skillAreas has {len(areas)}")
    for j in c["jobs"]:
        jid = j.get("id", "?")
        for k in ("id", "company", "from", "to"):
            if k not in j:
                err.append(f'job {jid}: missing "{k}"')
        warn += [f'job {jid}: case "{k}" not in cases {list(cases)}' for k in j.get("cases", []) if k not in cases]
        warn += [f'job {jid}: skill "{s[0]}" not in skillAreas' for s in j.get("skills", []) if s[0] not in areas]
    used = {s[0] for j in c["jobs"] for s in j.get("skills", [])}
    warn += [f'skillAreas "{a}" not used by any job' for a in areas if a not in used]
    return err, warn


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "content.json"
    try:
        with open(path, encoding="utf-8-sig") as f:
            data = json.load(f)
    except (OSError, ValueError) as e:
        sys.exit(f"ERROR: {path} is not valid JSON: {e}")
    err, warn = check(data)
    for w in warn:
        print(f"::warning::{w}")
    for e in err:
        print(f"::error::{e}")
    sys.exit(1 if err else 0)
