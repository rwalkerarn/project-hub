#!/usr/bin/env python3
"""Make small hub updates in hub-data.json without reading or rewriting the whole file.

  python3 hub_edit.py hub-data.json show PATH [--grep TEXT]
      Print the items at PATH, one per line with its index, optionally only those containing TEXT.
  python3 hub_edit.py hub-data.json ops OPS.json
      Apply a list of changes, then add the changelog line and set the "updated" date.

PATH is dotted keys and list indexes into the data, with * matching every item of a list:
  HUB.tasks.*.items   (grouped tasks in the bundled template)   TASKS   (a plain list)
Ops, as a JSON list:
  {"op":"add", "path":"HUB.issues.0.items", "value":{...}, "at":0}   insert (default: at the end)
  {"op":"set", "path":"HUB.tasks.*.items", "match":"Login page", "key":"s", "value":"done"}
        change one field of the single item whose text contains match (key: a field name or column index)
  {"op":"replace", "path":"HUB.status", "value":"..."}   replace a value; a list may not get shorter
  {"op":"log", "text":"What changed"}    changelog entry, dated today, added at the top
Options for ops: --log PATH (default: HUB.log if present, else LOG), --updated PATH (default HUB.updated).
Rules it enforces: nothing is deleted, a match must find exactly one item, every update has a log entry."""
import json, sys, datetime

def today():
    d = datetime.date.today(); return f"{d.day} {d:%b %Y}"

def resolve(data, path):
    """Return a list of (container, key) pairs for PATH; * fans out over list items."""
    nodes = [(None, None, data)]
    for part in path.split("."):
        nxt = []
        for _, _, node in nodes:
            if part == "*":
                nxt += [(node, i, v) for i, v in enumerate(node)]
            else:
                k = int(part) if isinstance(node, list) else part
                nxt.append((node, k, node[k]))
        nodes = nxt
    return nodes

def get(data, path): return [v for _, _, v in resolve(data, path)]

def fail(msg): sys.exit("hub_edit: " + msg)

def main():
    a = sys.argv[1:]
    if len(a) < 3: fail(__doc__)
    f, cmd = a[0], a[1]
    data = json.load(open(f, encoding="utf8"))
    opt = lambda name, default: a[a.index(name) + 1] if name in a else default
    if cmd == "show":
        g = opt("--grep", "").lower()
        for lst in get(data, a[2]):
            items = lst if isinstance(lst, list) else [lst]
            for i, item in enumerate(items):
                s = json.dumps(item, ensure_ascii=False)
                if g in s.lower(): print(i, s[:300])
        return
    if cmd != "ops": fail("command must be show or ops")
    ops = json.load(open(a[2], encoding="utf8"))
    log_path = opt("--log", "HUB.log" if isinstance(data.get("HUB"), dict) and "log" in data["HUB"] else "LOG")
    upd_path = opt("--updated", "HUB.updated")
    logged = False
    for o in ops:
        op = o.get("op")
        if op == "add":
            (lst,) = get(data, o["path"]); lst.insert(o.get("at", len(lst)), o["value"])
        elif op == "set":
            hits = [it for lst in get(data, o["path"]) for it in lst
                    if o["match"].lower() in json.dumps(it, ensure_ascii=False).lower()]
            if len(hits) != 1: fail(f"set '{o['match']}' matched {len(hits)} items, needs exactly 1")
            hits[0][o["key"]] = o["value"]
        elif op == "replace":
            ((parent, key, old),) = resolve(data, o["path"])
            if isinstance(old, list) and len(o["value"]) < len(old):
                fail(f"replace would shorten {o['path']}: hubs never delete items, mark them done instead")
            parent[key] = o["value"]
        elif op == "log":
            (lst,) = get(data, log_path)
            shape = lst[0] if lst else {"d": "", "t": ""}
            lst.insert(0, [today(), o["text"]] if isinstance(shape, list) else {"d": today(), "t": o["text"]})
            logged = True
        else:
            fail(f"unknown op {op!r}")
    if not logged: fail("every hub update needs a log op (a changelog line)")
    try:
        ((parent, key, _),) = resolve(data, upd_path); parent[key] = today()
    except (KeyError, IndexError, TypeError):
        pass
    json.dump(data, open(f, "w", encoding="utf8"), ensure_ascii=False, indent=1)
    print("ok", f, len(json.dumps(data, ensure_ascii=False).encode()), "bytes")

if __name__ == "__main__":
    main()
