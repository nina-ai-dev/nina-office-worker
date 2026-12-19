#!/usr/bin/env bash
# certify.sh: her personality's certification here. Its units byte-equal with nina-narratives' workspaces/personality
# (NINA_NARRATIVES: its checkout, where the catalog's own certification runs her rules: sitl/certify.sh), her ontology
# a link and never a copy, the image built (METISC: the pinned compiler) and one of image.golden's, and that image
# the one this plugin ships, with no machine's paths in it.
set -euo pipefail
cd "$(dirname "$0")"
: "${METISC:?set the pinned compiler}" "${NINA_NARRATIVES:?set the nina-narratives checkout}"
src="$NINA_NARRATIVES/workspaces/personality/domains"
# The units are copies (the plugin is installed alone), never changed here: a difference is a re-sync.
n=0
while IFS= read -r -d '' f; do
  rel=${f#domains/}
  cmp -s "$f" "$src/$rel" || { echo "certify: domains/$rel differs from nina-narratives' ($src/$rel): copy it again" >&2; exit 1; }
  n=$((n + 1))
done < <(find domains -type f -not -path 'domains/build/*' -not -name image.golden -not -name SOURCES.md -print0)
[ "$n" -gt 0 ] || { echo "certify: no unit to check under domains/" >&2; exit 1; }
# ...and none is missing here (a unit added there is copied here)
while IFS= read -r -d '' f; do
  rel=${f#"$src"/}
  [ -f "domains/$rel" ] || { echo "certify: nina-narratives has $rel and this plugin does not: copy it" >&2; exit 1; }
done < <(find -L "$src" -type f -not -path "$src/build/*" -not -path '*/records/*' -not -path '*/sim/*' -not -path '*/.metis/*' -not -path '*/__pycache__/*' -not -name image.golden -print0)
echo "certify: $n units as nina-narratives has them"
# Her ontology: one for every image, and no copy of it here (the user, 2026-12-15).
[ -L domains/ontology ] || { echo "certify: domains/ontology is not a link: her ontology is never copied here" >&2; exit 1; }
[ "$(realpath domains/ontology)" = "$(realpath "$NINA_NARRATIVES/ontology")" ] || { echo "certify: domains/ontology is not \$NINA_NARRATIVES/ontology (check out nina-narratives beside this one)" >&2; exit 1; }
# The image ships and this repository is public: its lock without this machine's paths, whenever this ends.
trap 'python3 scripts/build_paths.py neutral domains >/dev/null 2>&1 || true' EXIT
report=$(cd domains && METIS_HOME="$PWD" "$METISC" build .)
# image.golden: one line for each nina-core it is certified with; this build is one of them
grep -Fx -f <(grep -v '^#' domains/image.golden | awk 'NF {print "image personality v-" $1}') <<<"$report"
# ...and it is the image this plugin ships (git-tracked under domains/build, the only one)
built=$(grep -o 'image personality v-[0-9a-f]*' <<<"$report" | sed 's/image personality v-//')
shipped=$(git ls-files domains/build | sed -n 's#^domains/build/personality\.image\.v-\([0-9a-f]*\)/.*#\1#p' | sort -u)
[ "$shipped" = "$built" ] || { echo "certify: built personality.image.v-$built, but this plugin ships '${shipped:-none}': git add domains/build/personality.image.v-$built (and its .gitignore line), git rm the other" >&2; exit 1; }
python3 scripts/build_paths.py neutral domains   # the last build's lock: neutral, or certify fails
echo "certify: her personality's image v-$built, built, certified and shipped"
