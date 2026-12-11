#!/usr/bin/env python3
"""check_specs — mechanical checks over a project's specs/ and context/ Markdown.

Run from the repo root:  python3 check_specs.py [ROOT ...] [--stale TERM ...] [--json]
ROOTs default to: specs context README.md CLAUDE.md (those that exist).

Checks
  link      a relative link points to a file that doesn't exist
  anchor    a link's #anchor matches no heading in the target file (GitHub slug rules)
  id        a cited UC-nn / ADR-nnn / Fnn / L-nnn doesn't exist; an AC-n cited in a feature folder
            (or as Fnn/AC-n anywhere) isn't defined there as **AC-n**
  dup       two files or folders share a UC, ADR or feature number
  index     an ADR, feature or use case missing from its index (decisions/README, 05-roadmap, features/README)
  stale     a --stale term still appears (e.g. an old package or file name)
Skipped: fenced code blocks, inline code, template files (_TEMPLATE*), links with <placeholders>, http(s)/mailto links.
Exit 0 when clean, 1 when something is reported. Standard library only; read-only.
"""
import argparse, json, os, re, sys
from collections import defaultdict

LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCE = re.compile(r"^\s*(```|~~~)")

def md_files(roots):
    out = []
    for r in roots:
        if os.path.isfile(r) and r.endswith(".md"):
            out.append(os.path.normpath(r))
        elif os.path.isdir(r):
            for d, dirs, files in os.walk(r):
                dirs[:] = [x for x in dirs if not x.startswith(".")]
                out += [os.path.normpath(os.path.join(d, f)) for f in files if f.endswith(".md")]
    return sorted(set(f for f in out if not os.path.basename(f).startswith("_TEMPLATE")))

def prose_lines(text):
    """(lineno, line) outside fenced code, with inline code and HTML comments blanked."""
    text = re.sub(r"<!--.*?-->", lambda m: re.sub(r"[^\n]", " ", m.group(0)), text, flags=re.S)
    fenced = False
    for i, line in enumerate(text.split("\n"), 1):
        if FENCE.match(line):
            fenced = not fenced
            continue
        if not fenced:
            yield i, re.sub(r"`[^`]*`", lambda m: " " * len(m.group(0)), line)

def slug(heading):
    h = re.sub(r"<[^>]+>", "", heading).strip().lower()
    h = re.sub(r"[`*_~]|\[([^\]]*)\]\([^)]*\)", lambda m: m.group(1) or "", h)
    h = "".join(c for c in h if c.isalnum() or c in " -_")
    return h.replace(" ", "-")

_anchor_cache = {}
def anchors(path):
    if path not in _anchor_cache:
        seen, out = defaultdict(int), set()
        for _, line in prose_lines(open(path, encoding="utf-8").read()):
            m = re.match(r"^\s{0,3}#{1,6}\s+(.*?)\s*#*\s*$", line)
            if m:
                s = slug(m.group(1))
                out.add(s if seen[s] == 0 else f"{s}-{seen[s]}")
                seen[s] += 1
        for m in re.finditer(r"<a\s+(?:name|id)=\"([^\"]+)\"", open(path, encoding="utf-8").read()):
            out.add(m.group(1))
        _anchor_cache[path] = out
    return _anchor_cache[path]

def inventory(specs="specs", context="context"):
    inv = {"uc": defaultdict(list), "adr": defaultdict(list), "f": defaultdict(list), "l": set(), "ac": defaultdict(set)}
    feat_root = os.path.join(specs, "features")
    if os.path.isdir(feat_root):
        for d, dirs, files in os.walk(feat_root):
            m = re.match(r"F(\d+)-", os.path.basename(d))
            if m and d != feat_root:
                inv["f"][int(m.group(1))].append(d)
                acs = set()
                for f in files:
                    if f.endswith(".md"):
                        acs |= set(int(x) for x in re.findall(r"\*\*AC-(\d+)\*\*", open(os.path.join(d, f), encoding="utf-8").read()))
                inv["ac"][int(m.group(1))] = acs  # defined as **AC-n** in the folder's use cases or plan
            for f in files:
                u = re.match(r"UC-(\d+)-.*\.md$", f)
                if u:
                    inv["uc"][int(u.group(1))].append(os.path.join(d, f))
    dec = os.path.join(specs, "decisions")
    if os.path.isdir(dec):
        for f in os.listdir(dec):
            a = re.match(r"ADR-(\d+)-.*\.md$", f)
            if a:
                inv["adr"][int(a.group(1))].append(os.path.join(dec, f))
    les = os.path.join(context, "lessons.md")
    if os.path.isfile(les):
        inv["l"] = set(int(x) for x in re.findall(r"^#{2,4}\s+L-(\d+)\b", open(les, encoding="utf-8").read(), re.M))
    return inv

def check(roots, stale_terms, specs="specs", context="context"):
    problems = []
    add = lambda kind, f, line, msg: problems.append({"kind": kind, "file": f, "line": line, "message": msg})
    inv = inventory(specs, context)
    files = md_files(roots)
    for f in files:
        text = open(f, encoding="utf-8").read()
        feat = re.search(r"/F(\d+)-[^/]+/", "/" + f.replace(os.sep, "/"))
        for i, line in prose_lines(text):
            for target in LINK.findall(line):
                if re.match(r"^(https?:|mailto:|tel:)", target) or "<" in target or ">" in target:
                    continue
                path, _, anc = target.partition("#")
                dest = os.path.normpath(os.path.join(os.path.dirname(f), path)) if path else f
                if not os.path.exists(dest):
                    add("link", f, i, f"{target} → {dest} does not exist")
                elif anc and dest.endswith(".md") and anc not in anchors(dest):
                    add("anchor", f, i, f"{target} → no heading #{anc} in {dest}")
            for n in re.findall(r"\bUC-(\d+)\b", line):
                if inv["uc"] and int(n) not in inv["uc"]:
                    add("id", f, i, f"UC-{n} has no file")
            for n in re.findall(r"\bADR-(\d+)\b", line):
                if inv["adr"] and int(n) not in inv["adr"]:
                    add("id", f, i, f"ADR-{n} has no file")
            for n in re.findall(r"(?<![\w/-])F(\d{2,})\b(?!-)", line):
                if inv["f"] and int(n) not in inv["f"]:
                    add("id", f, i, f"F{n} has no feature folder")
            for n in re.findall(r"\bL-(\d{3,})\b", line):
                if inv["l"] and int(n) not in inv["l"]:
                    add("id", f, i, f"L-{n} is not in {context}/lessons.md")
            for fn, ac in re.findall(r"\bF(\d+)/AC-(\d+)\b", line):
                if int(fn) in inv["ac"] and int(ac) not in inv["ac"][int(fn)]:
                    add("id", f, i, f"F{fn}/AC-{ac} doesn't exist in that feature")
            if feat and int(feat.group(1)) in inv["ac"]:
                for ac in re.findall(r"(?<![/*])\bAC-(\d+)\b(?!\*)", line):
                    if int(ac) not in inv["ac"][int(feat.group(1))]:
                        add("id", f, i, f"AC-{ac} is not defined (as **AC-{ac}**) in this feature")
            for term in stale_terms:
                if term in line:
                    add("stale", f, i, f"stale term {term!r}")
    for kind, label in (("uc", "UC"), ("adr", "ADR"), ("f", "F")):
        for n, paths in sorted(inv[kind].items()):
            if len(paths) > 1:
                add("dup", paths[0], 0, f"{label} number {n} used by: " + ", ".join(paths))
    def index_has(index, needle):
        return os.path.isfile(index) and needle in open(index, encoding="utf-8").read()
    dec_index = os.path.join(specs, "decisions", "README.md")
    if os.path.isfile(dec_index):
        for n, paths in inv["adr"].items():
            for p in paths:
                if not index_has(dec_index, os.path.basename(p)):
                    add("index", dec_index, 0, f"{os.path.basename(p)} is not listed")
    roadmap, findex = os.path.join(specs, "05-roadmap.md"), os.path.join(specs, "features", "README.md")
    for n, paths in inv["f"].items():
        for p in paths:
            rel = os.path.relpath(p, specs).replace(os.sep, "/")
            if os.path.isfile(roadmap) and not index_has(roadmap, rel):
                add("index", roadmap, 0, f"feature {os.path.basename(p)} is not linked")
            if os.path.isfile(findex) and not index_has(findex, os.path.relpath(p, os.path.dirname(findex)).replace(os.sep, "/")):
                add("index", findex, 0, f"feature {os.path.basename(p)} is not listed")
    if os.path.isfile(findex):
        for n, paths in inv["uc"].items():
            for p in paths:
                if not index_has(findex, os.path.basename(p)):
                    add("index", findex, 0, f"{os.path.basename(p)} is not listed")
    return files, problems

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("roots", nargs="*")
    ap.add_argument("--stale", nargs="*", default=[], metavar="TERM")
    ap.add_argument("--specs", default="specs"); ap.add_argument("--context", default="context")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    roots = a.roots or [r for r in (a.specs, a.context, "README.md", "CLAUDE.md") if os.path.exists(r)]
    files, problems = check(roots, a.stale, a.specs, a.context)
    if a.json:
        print(json.dumps({"files": len(files), "problems": problems}, ensure_ascii=False, indent=1))
    else:
        by_file = defaultdict(list)
        for p in problems:
            by_file[p["file"]].append(p)
        for f in sorted(by_file):
            print(f)
            for p in sorted(by_file[f], key=lambda p: p["line"]):
                print(f"  {p['line'] or '-':>4}  {p['kind']:<6} {p['message']}")
        counts = defaultdict(int)
        for p in problems: counts[p["kind"]] += 1
        print(f"{len(files)} files checked · " + (", ".join(f"{v} {k}" for k, v in sorted(counts.items())) or "no problems"))
    sys.exit(1 if problems else 0)

if __name__ == "__main__":
    main()
