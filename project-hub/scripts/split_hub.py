#!/usr/bin/env python3
"""Split a one-file hub page into index.html (layout and code) and hub-data.json (content).

After the split, a content update reads and rewrites only the small data file, not the whole page.
Usage: python3 split_hub.py IN.html OUT_DIR NAME[,NAME...]
NAME is a top-level `const NAME = <object or array literal>;` in the page's main <script>
(for the bundled template: HUB). Needs node to evaluate the literals."""
import sys, json, subprocess, re, os

def stmt_end(s, i):
    """Index just past the end of the statement starting at i (respects strings and comments)."""
    depth, q, j = 0, None, i
    while j < len(s):
        c = s[j]
        if q:
            if c == "\\": j += 2; continue
            if c == q: q = None
        elif c in "\"'`": q = c
        elif s.startswith("//", j): j = s.index("\n", j); continue
        elif s.startswith("/*", j): j = s.index("*/", j) + 2; continue
        elif c in "([{": depth += 1
        elif c in ")]}": depth -= 1
        elif c == ";" and depth == 0: return j + 1
        elif c == "\n" and depth == 0 and j > i: return j
        j += 1
    raise ValueError("statement has no end")

def main():
    src, out, names = sys.argv[1], sys.argv[2], sys.argv[3].split(",")
    page = open(src, encoding="utf8").read()
    m = re.search(r"<script>(.*?)</script>", page, re.S)
    if not m: sys.exit("no inline <script> found")
    body = m.group(1)
    pieces = {}
    for n in names:
        d = re.search(r"^\s*const\s+" + re.escape(n) + r"\s*=", body, re.M)
        if not d: sys.exit("no top-level const " + n)
        a = d.start() + len(d.group(0)) - len(d.group(0).lstrip())
        pieces[n] = body[a:stmt_end(body, d.end())]
    js = "\n".join(p.replace("const", "var", 1) for p in pieces.values())
    js += "\nconst o={};for(const n of %s)o[n]=eval(n);process.stdout.write(JSON.stringify(o))" % json.dumps(names)
    data = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout)
    for n, v in data.items():  # a stray double comma in an array literal becomes null: drop it
        if isinstance(v, list) and None in v:
            data[n] = [x for x in v if x is not None]; print("dropped empty slots in", n)
    for p in pieces.values():
        body = body.replace(p, "", 1)
    inner = body.strip()
    if inner.startswith("{") and inner.endswith("}"):  # the template wraps its code in a block
        inner = inner[1:-1]
    loader = ('let D;\ntry{const r=await fetch("hub-data.json",{cache:"no-store"});if(!r.ok)throw new Error(r.status);D=await r.json()}\n'
              'catch(e){document.body.insertAdjacentHTML("afterbegin","<p style=\\"padding:1em\\">The hub data file didn\\u2019t load. Reload the page.</p>");return}\n'
              "const {" + ",".join(names) + "}=D;\n")
    new_script = "<script>\n(async()=>{\n" + loader + inner.strip("\n") + "\n})();\n</script>"
    page = page[:m.start()] + new_script + page[m.end():]
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "index.html"), "w", encoding="utf8").write(page)
    dj = json.dumps(data, ensure_ascii=False, indent=1)
    open(os.path.join(out, "hub-data.json"), "w", encoding="utf8").write(dj)
    print("index.html", len(page.encode()), "bytes; hub-data.json", len(dj.encode()), "bytes")

if __name__ == "__main__":
    main()
