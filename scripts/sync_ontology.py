#!/usr/bin/env python3
"""sync_ontology.py: domains/ontology, a copy of what her host reads of nina-narratives' ontology/.

    scripts/sync_ontology.py NINA_NARRATIVES            copy it again (files no longer read are removed)
    scripts/sync_ontology.py NINA_NARRATIVES --check    exit 1 when the copy is not byte-equal (certify.sh)

What is read: ontology.llp and every file it includes, transitively (her rules and their facts: the office director
includes it), provides.yaml (her host's carriers, stocks, plans, occurrences, advice) and classes/above.tsv (how a
class of the united vocabulary is judged as one of hers: nina-live core/judged.go). Her vocabulary, its tools and her
traces stay in nina-narratives: the plugin is installed alone, and carries only this.
"""
import filecmp
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
COPY = os.path.join(HERE, "..", "domains", "ontology")
ALSO = ["provides.yaml", "classes/above.tsv"]


def wanted(root):
    """→ the paths under root her host reads, relative to it."""
    root, seen = os.path.realpath(root), set()

    def walk(p):
        p = os.path.realpath(p)
        if p in seen:
            return
        if not p.startswith(root + os.sep):
            sys.exit(f"{p}: included from outside {root}")
        seen.add(p)
        text = re.sub(r"%.*", "", open(p).read())
        for inc in re.findall(r'\binclude\s+"([^"]+)"', text):
            walk(os.path.join(os.path.dirname(p), inc))

    walk(os.path.join(root, "ontology.llp"))
    return sorted({os.path.relpath(p, root) for p in seen} | set(ALSO))


def have(copy):
    return sorted(os.path.relpath(os.path.join(d, f), copy) for d, _, fs in os.walk(copy) for f in fs)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    if len(args) != 1:
        print(__doc__)
        return 2
    src = os.path.join(args[0], "ontology")
    want = wanted(src)
    if "--check" in sys.argv:
        bad = sorted(set(want) ^ set(have(COPY))) + [p for p in want if os.path.exists(os.path.join(COPY, p))
                                                      and not filecmp.cmp(os.path.join(src, p), os.path.join(COPY, p), shallow=False)]
        for p in bad:
            print(f"domains/ontology/{p}: not nina-narratives' ontology/{p}: run scripts/sync_ontology.py again", file=sys.stderr)
        return 1 if bad else 0
    shutil.rmtree(COPY, ignore_errors=True)
    for p in want:
        os.makedirs(os.path.dirname(os.path.join(COPY, p)), exist_ok=True)
        shutil.copyfile(os.path.join(src, p), os.path.join(COPY, p))
    print(f"domains/ontology: {len(want)} files of {os.path.realpath(src)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
