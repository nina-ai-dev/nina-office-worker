"""The shipped image's lock without the paths of the machine that built it (nina-controller, 2026-12-13: the fix belongs
in the tool, not in care).

metisc writes the absolute paths it read into image.lock: the plugin's domains (/home/<person>/.../domains) and
metis-lang's iface. The image ships (domains/build/office.image.v-<image.golden>, README 0.4.2) and the repository is
public, so certify.sh calls this after each build; a rebuild never leaves a machine's paths there. No hash in the image
covers the lock (its members' hashes are of their own files), so the image stays image.golden's.

    python3 scripts/build_paths.py neutral domains     every image.lock under domains/build with neutral paths;
                                                       exit 1 when a home path is left in one
    python3 scripts/build_paths.py check FILE...       exit 1 when a file carries an absolute home path (CI: the
                                                       tracked files under domains/build)
"""
import re
import sys
from pathlib import Path

DOMAINS = "/build/office-worker/domains"     # 0.4.2's neutral names
IFACE = "/build/metis-lang/iface"
HOME = re.compile(r"/home/|/Users/")
_IFACE = re.compile(r'"[^"]*/metis-lang/iface(?=[/"])')


def neutral_text(text, domains):
    """The lock's text with the domains folder (absolute: as reached, and resolved) and metis-lang's iface named
    neutrally."""
    for d in sorted({str(Path(domains).absolute()), str(Path(domains).resolve())}, key=len, reverse=True):
        text = text.replace(d, DOMAINS)
    return _IFACE.sub('"' + IFACE, text)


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
        bad = carrying(argv[1:])
        for b in bad:
            print("build_paths: an absolute home path in a shipped build file: " + b, file=sys.stderr)
        return 1 if bad else 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
