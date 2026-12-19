"""The shipped image's lock without the paths of the machine that built it (nina-controller, 2026-12-13: the fix belongs
in the tool, not in care).

metisc writes the absolute paths it read into image.lock: the plugin's domains (/home/<person>/.../domains) and
metis-lang's iface. The image ships (domains/build/office.image.v-<image.golden>, README 0.4.2) and the repository is
public, so certify.sh calls this after each build; a rebuild never leaves a machine's paths there. No hash in the image
covers the lock (its members' hashes are of their own files), so the image stays image.golden's.

    python3 scripts/build_paths.py neutral domains     every image.lock under domains/build with neutral paths;
                                                       exit 1 when a home path is left in one
    python3 scripts/build_paths.py check [FILE...]     exit 1 when a file carries an absolute home path; no FILE:
                                                       every tracked file under domains/build (git ls-files), and
                                                       exit 2 when there is none to check, never a silent pass
"""
import json
import re
import subprocess
import sys
from pathlib import Path

DOMAINS = "/build/personality-plugin/domains"   # the neutral names (0.4.2 to 0.6.0: /build/office-worker/domains)
IFACE = "/build/metis-lang/iface"
HOME = re.compile(r"/home/|/Users/")
REPO = Path(__file__).resolve().parent.parent


def _prefix(text, old, new):
    """Every path that is old or under it (a JSON string's start, then the end or a /) named new instead."""
    return re.sub(r'"' + re.escape(old) + r'(?=[/"])', lambda _: '"' + new, text)


def neutral_text(text, domains):
    """The lock's text with its places named neutrally, by what the lock itself says it read (its "places": root and
    home, the domains; std, the iface it was built with, whatever its folder is called: nina-controller's
    metis-lang-abi4), and every path under each; the domains folder as reached and resolved too."""
    try:
        places = json.loads(text).get("places") or {}
    except (ValueError, AttributeError):
        places = {}
    olds = {str(Path(domains).absolute()): DOMAINS, str(Path(domains).resolve()): DOMAINS}
    for place, new in (("root", DOMAINS), ("home", DOMAINS), ("std", IFACE)):
        old = places.get(place) if isinstance(places, dict) else None
        if isinstance(old, str) and old.rstrip("/") not in ("", new):
            olds[old.rstrip("/")] = new
    for old in sorted(olds, key=len, reverse=True):   # the longest first: a place inside another keeps its own name
        text = _prefix(text, old, olds[old])
    return text


def neutral(domains):
    """Every image.lock under domains/build rewritten; the locks a home path is still in."""
    left = []
    domains = Path(domains)
    for lock in sorted((domains / "build").glob("*/image.lock")):
        text = lock.read_text()
        new = neutral_text(text, domains)
        if new != text:
            lock.write_text(new)
        if HOME.search(new):
            left.append(lock)
    return left


def tracked(repo=REPO):
    """The tracked files under domains/build (git ls-files), as paths."""
    out = subprocess.run(["git", "-C", str(repo), "ls-files", "-z", "domains/build"], capture_output=True, check=True).stdout
    return [Path(repo) / f for f in out.decode().split("\0") if f]


def carrying(files):
    """The files that carry an absolute home path (a line of each)."""
    out = []
    for f in files:
        try:
            text = Path(f).read_text(errors="replace")
        except (IsADirectoryError, FileNotFoundError):
            continue
        for line in text.splitlines():
            if HOME.search(line):
                out.append("%s: %s" % (f, line.strip()[:160]))
                break
    return out


def main(argv):
    if len(argv) >= 2 and argv[0] == "neutral":
        left = neutral(argv[1])
        for lock in left:
            print("build_paths: %s still carries a home path after it was made neutral" % lock, file=sys.stderr)
        return 1 if left else 0
    if argv and argv[0] == "check":
        files = argv[1:]
        if not files:
            files = tracked()
            if not files:
                print("build_paths: check: no tracked file under domains/build to check (name the files)", file=sys.stderr)
                return 2
        bad = carrying(files)
        for b in bad:
            print("build_paths: an absolute home path in a shipped build file: " + b, file=sys.stderr)
        return 1 if bad else 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
